// A pixel is the centre of one independent four-site state in EACH lane.
// A lane is a whole field. No events, aggregates or signs cross lanes.
// Only the renderer and examiner use movie identity. Strengths in sixths.
typedef unsigned char U8;
typedef unsigned short U16;
typedef unsigned int U32;
#define EACH int z=blockIdx.x*blockDim.x+threadIdx.x, l=blockIdx.y; if(z>=n) return
#define DEV __device__ __forceinline__

DEV int modx(int x, int w){ int r=x%w; return r<0 ? r+w : r; }
DEV int sat(int x){ return x<0 ? 0 : x>255 ? 255 : x; }
DEV int pop4(int p){return (p&1)+((p>>1)&1)+((p>>2)&1)+((p>>3)&1);}

// One small instruction per picture, lane and strip. (column shift,
// added brightness, visible, decoded frame number). The top/bottom halves
// can have different repetition lengths. Only the texture tiles, never wires.
extern "C" __global__ void render_detail(const U8 *base, const int *plan, U8 *image,
    int w, int h, int n, int tick, int up, int down, int clip){
    EACH;
    int y=z/w,x=z-y*w, strip=y>=h/2;
    const int *p=plan+((tick*4+l)*2+strip)*4;
    int val=0;
    if(clip) val=base[(long long)p[3]*n+z];
    else if(p[2]){
        int pitch=up>down ? up : down;
        val=sat((int)base[y*pitch+modx(x-p[0],strip ? down : up)]+p[1]);
    }
    image[l*n+z]=(U8)val;
}

DEV int responds(int i,int x,int bit,int old,int incoming,int half,
                  int a,int b,int c,int &contacts){
    if(x>=128+half){contacts|=(bit<<4); return bit;}
    if(x<128-half) return 0;
    contacts|=bit;
    if(incoming&bit) return bit;
    // Three other bits in ascending order, skipping this site.
    int q=(old&(bit-1)) | ((old>>(i+1))<<i);
    int sum=(q&1?a:0)+(q&2?b:0)+(q&4?c:0);
    return (pop4(q)*(a+b+c)>3*sum) ? bit : 0;
}

// Synchronous step. The table belongs exclusively to this thread.
// The previous pulses, also used for wires, never alias the next ones.
extern "C" __global__ void field_detail(const U8 *image, U16 *table,
    const U8 *old, U8 *next, U8 *contacts, U8 *delivered, int w,int h,int n,int s,int half,
    int groups,int freeze,int disconnect){
    EACH;
    int y=z/w, x=z-y*w, mode=(l/4==1 && groups==2) ? 2 : l/4;
    const U8 *a=image+(l%4)*n;
    const U8 *r=old+l*n;
    int p=r[z], in=0, opt=0, cut=h/2;
    if(!disconnect && mode!=2){
        if(y && !(mode==1 && (y==cut-s || y==cut+s))) in|=(r[z-w]&4)>>2;
        if(x+1<w) in|=(r[z+1]&8)>>2;
        if(y+1<h && !(mode==1 && (y+1==cut-s || y+1==cut+s))) in|=(r[z+w]&1)<<2;
        if(x) in|=(r[z-1]&2)<<2;
    }
    delivered[l*n+z]=(U8)in;  // copy before the light gate
    U16 *q=table+6*l*n+z;
    int ne=q[0],ns=q[n],nw=q[2*n],es=q[3*n],ew=q[4*n],sw=q[5*n];
    int fired=responds(0,y>=s?a[z-s*w]:0,1,p,in,half,ne,ns,nw,opt);
    fired|=responds(1,x+s<w?a[z+s]:0,2,p,in,half,ne,es,ew,opt);
    fired|=responds(2,y+s<h?a[z+s*w]:0,4,p,in,half,ns,es,sw,opt);
    fired|=responds(3,x>=s?a[z-s]:0,8,p,in,half,nw,ew,sw,opt);
    next[l*n+z]=(U8)fired;
    contacts[l*n+z]=(U8)opt;
    int k=pop4(fired);
    if(!freeze && k>1){
        int add=k==2 ? 6 : (k==3 ? 3 : 2);
        if((fired&3)==3) q[0]=ne+add;
        if((fired&5)==5) q[n]=ns+add;
        if((fired&9)==9) q[2*n]=nw+add;
        if((fired&6)==6) q[3*n]=es+add;
        if((fired&10)==10) q[4*n]=ew+add;
        if((fired&12)==12) q[5*n]=sw+add;
    }
}

DEV int four_pairs(const U8 *v,int n,int rem){
    int a=v[0], b=v[n], c=v[2*n], d=v[3*n];
    return (a!=v[rem*n]) | ((a!=v[(3-rem)*n])<<1) | ((a!=d)<<2) | ((b!=c)<<3);
}

// Each line is one row of the examiner's record. A video of unknown origin
// always uses the fixed comparisons 01,02,03,12. No temporal input stored.
extern "C" __global__ void history_detail(const U8 *p,const U8 *o,U32 *hist, U32 *alt,
    const U8 *delivered, U16 *arrivals,
    int w,int h,int n,int tick,int clip,int s){
    EACH;
    int rem=(clip || (z/w<h/2)) ? 1 : 2;
    int diff=four_pairs(p+4*l*n+z,n,rem);
    int direct=four_pairs(o+4*l*n+z,n,rem);
    U32 k=hist[l*n+z];
    if((diff&1) && !(k&1)) k|=((U32)(tick+1)<<8);
    hist[l*n+z]=k|diff|(direct<<4);
    const U8 *v=p+4*l*n+z,*a=o+4*l*n+z;
    int df=(v[3*n]!=v[(3-rem)*n])|((v[3*n]!=v[rem*n])<<1);
    int dr=(a[3*n]!=a[(3-rem)*n])|((a[3*n]!=a[rem*n])<<1);
    U32 q=alt[l*n+z];
    if((df&1) && !(q&1)) q|=((U32)(tick+1)<<8);
    alt[l*n+z]=q|df|(dr<<4);
    // Each bit refers to one pair. Light code bits 0..3 are intermediate,
    // bits 4..7 high. Compare at the receiving instant, never on send.
    const U8 *m=delivered+4*l*n+z;
    int hits=0;
    #pragma unroll
    for(int j=0;j<6;j++){
        int ia=(j>=4 ? 3 : j==3 ? 1 : 0);
        int ib=(j==0||j==5) ? rem : (j==1||j==4) ? 3-rem : (j==2 ? 3 : 2);
        int difference=m[ia*n]^m[ib*n];
        hits |= (difference!=0)<<j;
        hits |= ((difference&a[ia*n]&a[ib*n]&15)!=0)<<(6+j);
    }
    if(!clip && (hits&17)){
        int y=z/w;
        int d=y<h/2 ? h/2-y : y-h/2+1;
        if(d>s && tick<1+2*(d-s)) hits|=4096;
    }
    arrivals[l*n+z]|=(U16)hits;
}

DEV int mask_detail(int z,int w,int h,int s){
    int y=z/w,x=z-y*w;
    return (y>=s)|((x+s<w)<<1)|((y+s<h)<<2)|((x>=s)<<3);
}

// One row of the ten forced frames in independent copies after darkness.
// First three bits are the ordered singleton trials, the top three their
// complements. They are legitimate individual raster probes, not one image.
DEV U32 tests3(int avail,int i,int a,int b,int c){
    if(!(avail&(1<<i))) return 0;
    int q=(avail&((1<<i)-1))|((avail>>(i+1))<<i);
    int t=a+b+c;
    U32 lo=((t>3*a) | ((t>3*b)<<1) | ((t>3*c)<<2)) & q;
    int comps=((q&6)==6)|(((q&5)==5)<<1)|(((q&3)==3)<<2);
    U32 hi=((t<3*a) | ((t<3*b)<<1) | ((t<3*c)<<2)) & comps;
    return (lo|(hi<<12))<<(3*i);
}

extern "C" __global__ void probe_detail(const U16 *table,U32 *probes,int w,int h,int n,int s){
    EACH;
    int av=mask_detail(z,w,h,s);
    const U16 *q=table+6*l*n+z;
    int a=q[0],b=q[n],c=q[2*n],d=q[3*n],e=q[4*n],f=q[5*n];
    probes[l*n+z]=tests3(av,0,a,b,c)|tests3(av,1,a,d,e)|
                  tests3(av,2,b,d,f)|tests3(av,3,c,e,f);
}

// Seven bits per comparison. The high four bits are validity checks.
// The inputs to the classification are post-film states, with old deliveries
// cleared for the three strength-dependent comparisons.
DEV U32 compare_pair(const U16 *a, const U16 *b, U32 pa, U32 pb,
                    int n,int av,int timeline,int optical,int last){
    int delta=(int)a[0]-b[0], raw=(delta!=0), unequal=0;
    #pragma unroll
    for(int j=1;j<6;j++){
        int v=(int)a[j*n]-b[j*n];
        raw|=v!=0; unequal|=v!=delta;
    }
    int usable= av==15 ? unequal : (pop4(av)==3 ? raw : 0);
    int report=(pa!=pb), named=((pa^pb)&2)!=0;
    return optical|(timeline<<1)|(last<<2)|(raw<<3)|(usable<<4)|(report<<5)|(named<<6);
}

extern "C" __global__ void compare_detail(const U16 *table, const U8 *old,
    const U32 *hist, const U32 *alt, const U16 *arrivals, const U32 *probes, U32 *flags, U32 *extra, U8 *pattern, int w, int h,
    int n, int s, int half, int clip, int ticks, int joint, int identical){
    EACH;
    int y=z/w;
    int rem=(clip || y<h/2) ? 1 : 2;
    int d=y<h/2 ? h/2-y : y-h/2+1;
    int av=mask_detail(z,w,h,s);
    U32 v=0, v2=0;
    int mark=0, fault=0;
    const U16 *a=table+l*24*n+z;
    const U32 *u=probes+l*4*n+z;
    const U8 *p=old+l*4*n+z;
    #pragma unroll
    for(int j=0;j<6;j++){
        int ia=(j>=4 ? 3 : j==3 ? 1 : 0);
        int ib=(j==0||j==5) ? rem : (j==1||j==4) ? 3-rem : (j==2 ? 3 : 2);
        U32 k=j<4 ? hist[l*n+z] : alt[l*n+z];
        int when=k>>8, jj=j%4;
        U32 r=compare_pair(a+ia*6*n,a+ib*6*n,u[ia*n],u[ib*n],n,av,
                           (k>>jj)&1,(k>>(4+jj))&1,p[ia*n]!=p[ib*n]);
        if(((r&12) && !(r&2)) || ((r&32) && !(r&16)) ||
           (u[ia*n]&(u[ia*n]>>12)&4095U)) fault|=1;
        if(!clip && jj==0 && d>s && ((r&1) || (l!=0 && r) ||
                     (when && when<2+2*(d-s)))) fault|=2;
        if(!half && (r&8) &&
           (clip ? (j<2 || j==3) : (j==2 || j==3 || joint || (jj==0 && d>s)))) fault|=4;
        if((identical && r) || when>ticks || (!!when!=!!(k&1))) fault|=8;
        if(j<4){
            v |= r<<(7*j);
            mark |= ((u[j*n]>>1)&1)<<j;
        }else v2 |= r<<(7*jj);
        v2 |= (U32)((r&68)==64)<<(14+j);
    }
    U32 hit=arrivals[l*n+z];
    U32 wire=hit&63U, mid=hit>>6;
    if(hit>=4096U || (mid&~wire) || (wire && (l==(clip?1:2) || identical)) || (!half && mid)) fault|=8;
    if(!clip && d>s && l!=0 && (wire&17U)) fault|=8;
    #pragma unroll
    for(int j=0;j<6;j++){
        U32 bits=j<4 ? (v>>(7*j)) : (v2>>(7*(j-4)));
        if((bits&3U)==2U && !(mid&(1U<<j))) fault|=8;
    }
    v2 |= hit<<20;
    pattern[l*n+z]=((av&5)==5) ? (U8)mark : 16;
    flags[l*n+z]=v|((U32)fault<<28);
    extra[l*n+z]=v2;
}

// A warp-independent population sum. No atomic changes to field states.
// Exactly one block (128 or 256 threads) per group, feature and row.
// Metric 45 is a count of validation failures and must always be zero.
DEV int item_detail(U32 f,U32 extra,int mark,int j){
    // Filter by identical direct category histories before summing.
    if(j>=78){
        int i=(j-78)/9, c=(j-78)%9;
        U32 r=i<4 ? (f>>(7*i)) : (extra>>(7*(i-4)));
        if(r&1U) return 0;
        if(c==0) return (extra>>(20+i))&1U;
        if(c==1) return (extra>>(26+i))&1U;
        if(c==8) return (extra>>(14+i))&1U;
        return (r>>(c-1))&1U;
    }
    if(j>=46) return (int)((extra>>(j-46))&1);
    return j<28 ? (int)((f>>j)&1) : (j<45 ? (mark==j-28) : (f>>28)!=0);
}

#ifndef ADA_HOST
extern "C" __global__ void rows_detail(const U32 *flags,const U32 *extra,const U8 *pattern,
    int *rows,int w,int h){
    int y=blockIdx.x, j=blockIdx.y, l=blockIdx.z, id=threadIdx.x;
    int off=(l*h+y)*w, sum=0;
    for(int x=id;x<w;x+=blockDim.x)
        sum+=item_detail(flags[off+x],extra[off+x],pattern[off+x],j);
    __shared__ int sub[256];
    sub[id]=sum;
    __syncthreads();
    for(int b=blockDim.x>>1;b;b>>=1){
        if(id<b) sub[id]+=sub[id+b];
        __syncthreads();
    }
    if(id==0) rows[(l*132+j)*h+y]=sub[0];
}
#endif


extern "C" __global__ void guard_detail(const U8 *pulse,const U8 *contacts,
    const U32 *probes,U32 *problem,int n,int w,int h,int s,int colour,int t){
    EACH;
    int y=z/w;
    if(y>=s && y+s<h && (y/s)%3==colour){
        int i=l*n+z;
        int expected=t==0 ? 0 : t==1 ? 4 : (int)((probes[i]>>1)&1);
        int optical=t==0 ? 0 : t==1 ? 64 : 1;
        U32 err=(pulse[i]!=expected)|((contacts[i]!=optical)<<1);
        if(err){
#ifdef ADA_HOST
            problem[3*colour+t] |= err;
#else
            atomicOr(problem+3*colour+t,err);
#endif
        }
    }
}
