// Execute each device entry as ordinary C++, one logical thread at a time.
// This tests indexing and data layout. It does not test CUDA or concurrency.
#include <algorithm>
#include <cassert>
#include <cstdint>
struct X { unsigned x; };
static X blockIdx, blockDim, threadIdx;
#define __CUDACC__ 1
#define __device__
#define __global__
#define __popc __builtin_popcount
#define __ffsll __builtin_ffsll
#define __ffs __builtin_ffs
#define __forceinline__ inline
static unsigned atomicCAS(unsigned *x,unsigned a,unsigned b){
    auto t=*x;if(t==a)*x=b;return t;
}
static void atomicExch(unsigned *x,unsigned v){*x=v;}
static void atomicAdd(unsigned *x,unsigned v){*x+=v;}
static void atomicMin(unsigned *x,unsigned v){*x=std::min(*x,v);}
#include "engine.cu"
static_assert(sizeof(Report)==24 && sizeof(U)==4 && sizeof(W)==8);
extern "C" void cpu_call(U what,U blocks,U width,void **data,U start,U sections,U back){
    blockDim.x=width;
    auto records=static_cast<Report*>(data[0]);
    auto future=static_cast<W*>(data[1]);
    U *v[6]={};
    for(U j=0;j<6;j++)v[j]=static_cast<U*>(data[j]);
    for(U b=0;b<blocks;b++){
        blockIdx.x=back?blocks-1-b:b;
        for(U t=0;t<width;t++){
            threadIdx.x=back?width-1-t:t;
            switch(what){
             case 0: prefixes(start,records,future);break;
             case 1: mark(records,v[1],v[2]);break;
             case 2: continuations(start,sections,v[0],v[1],
                              static_cast<Report*>(data[2]),static_cast<W*>(data[3]),v[4],v[5]);break;
             case 3: check_triples(v[0],static_cast<Report*>(data[1]),static_cast<W*>(data[2]));break;
             default: assert(false);
            }
        }
    }
}
