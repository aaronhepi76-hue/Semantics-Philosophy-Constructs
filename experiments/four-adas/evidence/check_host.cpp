// Implementation check only, before any discovery run. With the same 64
// contacts, family, storage, inheritance and variation as the public plan,
// emulate the CUDA collectives and compare every word against a scalar,
// unpacked history on reserved cases. Any difference, output overrun or
// invalid shuffle source refutes this build. No expected output is assumed.
#include <ucontext.h>
#include <vector>
#include <array>
#include <cstdint>
#include <iostream>
#include <cassert>

struct Index { unsigned x; } threadIdx, blockIdx, blockDim;
#define __global__
#define __device__
#define __forceinline__ inline
int __popcll(unsigned long long x) { return __builtin_popcountll(x); }

static ucontext_t scheduler, fibers[32];
static char stacks[32][32768];
unsigned warp, current;
unsigned msk[32], values[32], command[32], src[32], ret[32];
unsigned rendezvous(unsigned mask,unsigned op,unsigned value,unsigned from=0) {
    msk[current]=mask;
    command[current]=op;
    values[current]=value;
    src[current]=from;
    swapcontext(&fibers[current],&scheduler);
    return ret[current];
}
unsigned __ballot_sync(unsigned mask,bool pred) {
    return rendezvous(mask,1,unsigned(pred));
}
unsigned __shfl_sync(unsigned mask,unsigned value,unsigned from) {
    return rendezvous(mask,2,value,from);
}
#include "engine.cu"
Wide first;
U count,seed,N,D,F,offers=2;
U *buf;
void laneFunction() {
    survey(first,count,seed,N,D,F,offers,buf);
    command[current]=0;
}
void simulateWarp() {
    for (int j=0; j<32; ++j) {
        getcontext(&fibers[j]);
        fibers[j].uc_link=&scheduler;
        fibers[j].uc_stack.ss_sp=stacks[j];
        fibers[j].uc_stack.ss_size=sizeof(stacks[j]);
        makecontext(&fibers[j],laneFunction,0);
    }
    unsigned active=~0u;
    while (active) {
        unsigned next=0u,op=0,ballots=0;
        for (current=0;current<32; ++current) if ((active>>current)&1) {
            threadIdx.x=current+warp;
            swapcontext(&scheduler,&fibers[current]);
            if (command[current]) {
                if (!op) op=command[current];
                assert(op==command[current]);
                next|=1u<<current;
                if (values[current]) ballots|=1u<<current;
            }
        }
        for (unsigned j=0;j<32;++j) if ((next>>j)&1) {
            assert(msk[j]==next);
            if (op==1) ret[j]=ballots;
            else { assert(src[j]<32 && ((next>>src[j])&1));
                ret[j]=values[src[j]]; }
        }
        active=next;
    }
}
U hash32(U z) {
    z^=z>>16;
    z*=0x7feb352d;
    z^=z>>15;
    z*=0x846ca68b;
    z^=z>>16;
    return z;
}

struct Person {U s=0,p=0,r=0;};
using World=std::vector<Person>;
using Lines=std::array<World,4>;
using Counts=std::array<int,4>;
Counts tally(const World& w) {
    Counts t={};
    for (auto i:w) t[2*i.p+i.r]++;
    return t;
}
bool allEqual(const World& a,const World& b,U Person::*field) {
    for (U j=0;j<N;j++) if (a[j].*field!=b[j].*field) return false;
    return true;
}
U a,b,q;
U pulse(const Person& p) { return p.s>=(q/2); }
U mark(U gen,U t,int alt) {
    if (gen==0 && t==16) return alt==0;
    if (gen==0 && t==17) return alt==1;
    if (!t) return 1;
    return hash32(b ^ (gen*0x85ebca6b) ^ (t*0xc2b2ae35))%2;
}
U singleStep(World &w, U x, bool life, bool isolated) {
    World old=w;
    U zero=0;
    for (U j=0;j<N;j++) {
        Person pre=old[j];
        U incoming=isolated?0:pulse(old[(N+j-1-pre.p)%N]);
        if (!j) zero=incoming;
        U h=hash32(a^((4*pre.s+2*x+incoming)*0x27d4eb2d));
        w[j].s=h%q;
        if (pre.s==q-1 && x && incoming) w[j].s^=(F?(j==0):j)%q;
        if (incoming) w[j].s^=pre.r;
        if (life && ((h>>16)&7)==0) w[j].p=1-pre.p;
        if (life && ((h>>19)&7)==0) w[j].r=1-pre.r;
    }
    return zero;
}
World parents(U alt,U kind) {
    World w(N);
    for(auto &i:w) i.s=q-1;
    for (U t=0;t<64;t++) singleStep(w,mark(0,t,alt),kind!=1,kind==0);
    return w;
}
bool samePulse(const Lines &w) {
    for (U j=0;j<N;j++) for (U l=1;l<4;l++)
        if (pulse(w[l][j])!=pulse(w[0][j])) return false;
    return true;
}
bool sameField(const Lines &w,U Person::*field) {
    for (U l=1;l<4;l++) if (!allEqual(w[0],w[l],field)) return false;
    return true;
}
void scalar(Wide key,U *out) {
    a=hash32(U(key)^seed);
    b=hash32(U(key>>32)^a^0x9e3779b9);
    q=1u<<D;
    auto isoP=parents(0,0),isoQ=parents(1,0);
    auto fixP=parents(0,1),fixQ=parents(1,1);
    auto P=parents(0,2),Q=parents(1,2);
    Lines start;
    for (U l=0;l<4;l++) {
        start[l]=l<2?P:Q;
        for (U j=0;j<N;j++) start[l][j].r=(l%2?Q:P)[j].r;
    }
    U word=0;
    auto bit=[&](int index,bool yes){ if(yes) word|=1u<<index; };
    bit(0,pulse(isoP[0]));bit(1,pulse(isoQ[0]));
    bit(2,pulse(fixP[0]));bit(3,pulse(fixQ[0]));
    bit(4,pulse(P[0]));bit(5,pulse(Q[0]));
    bit(6,allEqual(isoP,isoQ,&Person::s));
    bit(7,!allEqual(P,Q,&Person::p));bit(8,!allEqual(P,Q,&Person::r));
    bit(9,P[0].p!=Q[0].p);bit(10,P[0].r!=Q[0].r);
    auto tp=tally(P),tq=tally(Q);
    bit(11,tp[2]+tp[3]==tq[2]+tq[3]);
    bit(12,tp[1]+tp[3]==tq[1]+tq[3]);
    bit(13,allEqual(P,Q,&Person::s));
    bit(14,tp==tq);
    bit(15,allEqual(fixP,fixQ,&Person::s));
    bit(16,tp==tq && tp==tally(start[1]) && tp==tally(start[2]));
    bit(17,allEqual(isoP,isoQ,&Person::p)&&allEqual(isoP,isoQ,&Person::r));
    U initial=word;
    for (U mode=0;mode<4;mode++) {
        Lines w=start;
        *(out++)=initial;
        for (U gen=1;gen<=64;gen++) {
            for(auto &h:w) for(U j=0;j<N;j++) {
                h[j].s=q-1;
                if (mode>=2) {
                    U v=hash32(b ^ 0xa511e9b3 ^ (gen * 0x9e3779b9) ^ (j * 0x7f4a7c15));
                    if(v%64==0) h[j].p^=1;
                    if((v>>6)%64==0) h[j].r^=1;
                }
            }
            bool birth=true;
            for(U l=1;l<4;l++) birth &= w[l][0].p==w[0][0].p && w[l][0].r==w[0][0].r;
            bool silent=samePulse(w),varied=false;
            for(U t=0;t<64;t++) {
                U m=0;
                for(U l=0;l<4;l++){
                    U pulseIn=singleStep(w[l],mark(gen,t,0),mode%2,false);
                    if(!l)m=pulseIn;
                    if(pulseIn!=m)varied=true;
                }
                silent &=samePulse(w);
            }
            if (gen==1||gen==4||gen==16||gen==64) {
                word=0;
                for(U l=0;l<4;l++) bit(l,pulse(w[l][0]));
                bit(4,silent);bit(5,sameField(w,&Person::s));
                bit(6,sameField(w,&Person::p));bit(7,sameField(w,&Person::r));
                bit(8,birth);bit(9,varied);
                *(out++)=word;
            }
        }
    }
}
U verified;
void check(U block) {
    blockDim.x=block;
    U total=count*4*std::min(N,32u);
    U blocks=(total+block-1)/block;
    std::vector<U> records(count*20+2,~0u),reference(count*20,~0u);
    buf=records.data()+1;
    for(blockIdx.x=0;blockIdx.x<blocks;++blockIdx.x)
        for(warp=0;warp<block;warp+=32) simulateWarp();
    assert(records.front()==~0u && records.back()==~0u);
    for(U i=0;i<count;i++) scalar(first+i,reference.data()+i*20);
    for(U j=0;j<reference.size();j++) {
        U bits=(j%5)?15:63;
        switch(offers){
        case 0: reference[j]&=~bits; break;
        case 1: reference[j]^=bits; break;
        case 3: reference[j]|=bits; break;
        }
    }
    for(U j=0;j<reference.size();j++) if(reference[j]!=buf[j]) {
        std::cerr<<"Mismatch "<<first+j/20<<" "<<N<<" "<<D<<" "<<F<<" word "<<j%20
                 <<" observed "<<buf[j]<<" reference "<<reference[j]<<std::endl;
        std::abort();
    }
    verified+=count;
}
int main() {
    seed=230237;first=512;count=1;
    for(F=0;F<2;F++)for(N=4;N<=64;N*=2)for(D=2;D<=16;D*=2) {
        check(128);
        first+=11;
    }
    seed=0xffffffff;first=999;count=5;N=4;F=1;D=8;check(64);
    seed=0;first=901;count=3;N=16;F=0;D=2;check(96);
    seed=123;first=811;count=2;N=64;F=1;D=16;check(256);
    seed=230237;first=0xfffffffffffffff0ull;count=3;N=8;F=1;D=4;check(128);
    seed=112;first=0xffffffffull;count=2;N=32;F=0;D=2;check(64);
    for(offers=0;offers<=3;offers++) check(64);
    std::cout<<verified<<" reserved case configurations, "<<verified*20
             <<" words matched, all collective masks and sentinels checked"<<std::endl;
}
