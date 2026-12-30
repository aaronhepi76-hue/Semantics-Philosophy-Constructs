// Exact image histories under at most two uniform displacements.
// Used unchanged by the CUDA module and the host check. No training or labels.
typedef unsigned int U;
typedef unsigned long long W;
#ifdef __CUDACC__
#define CALL __device__ __forceinline__
#define UNROLL _Pragma("unroll")
#define POP(x) __popc(x)
#else
#define CALL inline
#define UNROLL
#define POP(x) __builtin_popcount(x)
#endif

// Rows are nibbles and the top-left position has the low bit.
CALL U move16(U f, int v) {
    int dx = v%3;
    if (dx==0) f=((f & 0xeeeeu)>>1) | ((f & 0x1111u)<<3);
    if (dx==2) f=((f & 0x7777u)<<1) | ((f & 0x8888u)>>3);
    if (v<3) return (f>>4) | ((f&15u)<<12);
    if (v>5) return ((f&4095u)<<4) | (f>>12);
    return f;
}
CALL W up(U f) {
    W x=f;
    x=(x|(x<<24))&0xff000000ffULL;
    x=(x|(x<<12))&0x000f000f000f000fULL;
    x=(x|(x<<6))&0x0303030303030303ULL;
    return (x|(x<<3))&0x1111111111111111ULL;
}
struct Report {
    W choices; // 45 bits of global supports, then p and q, nine bits each.
    W number;  // 16 counts, four bits each
    W edges;   // possible equal horizontal, vertical, then possible unequal
};
CALL bool equal_report(const Report &a,const Report &b){
    return a.choices==b.choices && a.number==b.number && a.edges==b.edges;
}
CALL W pairbit(int u,int v){
    return 1ULL<<(u*(u+1)/2+v); // u >= v
}
CALL Report inspect_prefix(U x,U m){
    U here[9], past[9], others[9]; W viable=0;
    U live=0;
    UNROLL
    for(int i=0;i<9;i++){
        here[i]=m & move16(x,i);
        past[i]=move16(here[i],8-i);
        others[i]=0;
    }
    UNROLL
    for(int i=0;i<9;i++){
        UNROLL
        for(int j=0;j<=i;j++){
            // i==j denotes one velocity. No silent extra velocities.
            if(here[i] && here[j] && ((here[i]|here[j])==m)
                                    && ((past[i]|past[j])==x)){
                viable |= pairbit(i,j);
                live |= (1u<<i)|(1u<<j);
                if(i!=j){
                    others[i] |= here[j];
                    others[j] |= here[i];
                }
            }
        }
    }
    W number=0, common=0, separate=0;
    if(viable) {
        UNROLL
        for(int i=0;i<9;i++){
            U a=(live&(1u<<i)) ? here[i] : 0;
            W b=a;
            if (a&1) viable |= 1ULL<<(45+i);
            if (a&2) viable |= 1ULL<<(54+i);
            number+=up(a);
            common |= (b&move16(a,3))|((b&move16(a,1))<<16);
            separate |= (b&move16(others[i],3))|((b&move16(others[i],1))<<16);
        }
    }
    return Report{viable,number,common|(separate<<32)};
}
CALL U middle(U i) { return (i<<2)|3; }
// The index only schedules comparisons. Unequal reports never merge.
CALL U slot_of(Report r){
    W x=(r.number*2654435761ULL)^(r.edges*2246822519ULL)^(r.choices*3266489917ULL);
    return (U)(x^(x>>17)^(x>>34)^(x>>51))&131071u;
}


constexpr W low45=(1ULL<<45)-1;
constexpr W samebits=0x100808104225ULL; // pairbit(i,i) for 0<=i<=8
#ifdef __CUDACC__
#define FIRST64(x) (__ffsll(x)-1)
#define FIRST32(x) (__ffs(x)-1)
#else
#define FIRST64(x) __builtin_ctzll(x)
#define FIRST32(x) __builtin_ctz(x)
#endif
CALL int high_of(int bit){
    return (bit>=1)+(bit>=3)+(bit>=6)+(bit>=10)
          +(bit>=15)+(bit>=21)+(bit>=28)+(bit>=36);
}
CALL W reverse_pairs(W bits){
    W out=0;
    bits &= low45;
    while(bits){
        int bit=FIRST64(bits), i=high_of(bit), j=bit-i*(i+1)/2;
        out |= pairbit(8-j,8-i);
        bits &= bits-1;
    }
    return out;
}
// All maximal legal path masks for a particular support can coexist.
// For each unordered pair in the result, the p and q lists therefore
// recover the precise ordered possibilities. Diagonals have separate bits.
CALL W triple(U x,U m,U y,W possible){
    W rel=0;
    while(possible){
        int bit=FIRST64(possible), i=high_of(bit), j=bit-i*(i+1)/2;
        possible &= possible-1;
        U a=move16(x,i)&m&move16(y,8-i);
        U b=move16(x,j)&m&move16(y,8-j);
        if(!a || !b || (a|b)!=m || (move16(a,8-i)|move16(b,8-j))!=x
                              || (move16(a,i)|move16(b,j))!=y)
            continue;
        if(a&1)rel |= 1ULL<<(45+i);
        if(b&1)rel |= 1ULL<<(45+j);
        if(a&2)rel |= 1ULL<<(54+i);
        if(b&2)rel |= 1ULL<<(54+j);
        if((a&3)==3)rel |= pairbit(i,i);
        if((b&3)==3)rel |= pairbit(j,j);
        if(((a&1)&&(b&2))||((b&1)&&(a&2)))rel |= pairbit(i,j);
    }
    return rel;
}
CALL U sharing(W r){
    return ((r&samebits)!=0) | (((r&(low45^samebits))!=0)<<1);
}

CALL U classify(const U *xs,U n,U m,U y,W both){
    if(!both)return 0;
    W first=0;
    U legal=0, flags=0, classes=0, singles=0;
    for(U k=0;k<n;k++){
        W r=triple(xs[k],m,y,both);
        if(!r)continue;
        ++legal;
        classes |= 1u<<sharing(r);
        U p=(r>>45)&511u;
        if(p!=16u && POP(p)==1){
            if(singles & (1u<<(8-FIRST32(p))))flags |= 64u;
            singles |= p;
        }
        if(!first)first=r;
        if(r!=first)flags |= 8u;
        if(legal>1 && !(flags&128u)){
            if((r>>45)==(first>>45) && r!=first)flags |= 128u;
            // A failure can be between two later members. Check them too.
            if(legal>=3 && (flags&8u) && !(flags&128u)){
                for(U j=0;j<k;j++){
                    W other=triple(xs[j],m,y,both);
                    if((r>>45)==(other>>45) && r!=other){flags|=128u;break;}
                }
            }
        }
    }
    if(!legal)return 0;
    return flags|1u|((legal<n)<<1)|((legal>=2)<<2)|((POP(classes)>1)<<4)
           |(((classes&6u)==6u)<<5);
}

#ifdef __CUDACC__
extern "C" __global__ void prefixes(U start,Report *all,W *future){
    U tid=blockIdx.x*blockDim.x+threadIdx.x;
    Report r=inspect_prefix(tid&65535u,middle(start+(tid>>16)));
    all[tid]=r;
    future[tid]=reverse_pairs(r.choices);
}
// At most half full. Compare every word. A concurrent insertion need only
// identify a representative per class. Reports are already immutable.
extern "C" __global__ void mark(const Report *all,U *table,U *keep){
    U tid=blockIdx.x*blockDim.x+threadIdx.x;
    Report r=all[tid];
    if(!r.choices)return;
    U pos=slot_of(r), base=(tid>>16)*131072u;
    while(true){
        U prev=atomicCAS(table+base+pos,~0u,tid);
        if(prev==~0u)break;
        if(equal_report(r,all[prev])){
            atomicExch(keep+prev,1u);
            atomicExch(keep+tid,1u);
            break;
        }
        pos=(pos+1u)&131071u;
    }
}

// Each block owns a disjoint residue class of last images in its group.
extern "C" __global__ void continuations(U start,U sections,
        const U *group,const U *xs,const Report *all,const W *future,
        U *counts,U *lowest){
    U g=blockIdx.x/sections, section=blockIdx.x-g*sections;
    U b=group[3*g], offset=group[3*g+1], n=group[3*g+2];
    U m=middle(start+b);
    W supports=all[(b<<16)+xs[offset]].choices&low45;
    for(U y=section*blockDim.x+threadIdx.x;y<65536u;y+=blockDim.x*sections){
        W both=supports&future[(b<<16)+y];
        if(!both)continue;
        U f=classify(xs+offset,n,m,y,both);
        while(f){
            U index=g*8+FIRST32(f);
            atomicAdd(counts+index,1u);
            atomicMin(lowest+index,y);
            f&=f-1;
        }
    }
}
extern "C" __global__ void check_triples(const U *xyz,Report *ab,W *out){
    U p=threadIdx.x+blockIdx.x*blockDim.x;
    U x=xyz[3*p], m=xyz[3*p+1], y=xyz[3*p+2];
    Report r=inspect_prefix(x,m);
    ab[p]=r;
    W both=r.choices & reverse_pairs(inspect_prefix(y,m).choices);
    out[p]=triple(x,m,y,both);
}
#endif
