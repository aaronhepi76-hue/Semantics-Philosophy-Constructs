// Serial host version for CPU comparisons. Compile via test_detail.py.
#define ADA_HOST 1
#define __global__
#define __device__
#define __forceinline__ inline
struct Vec { int x,y,z; };
static thread_local Vec blockIdx, threadIdx, blockDim={1,1,1};
#include "engine.cu"
extern "C" void cpu_render_detail(int lanes,const U8 *base, const int *plan, U8 *image,
    int w, int h, int n, int tick, int up, int down, int clip){
    for(blockIdx.y=0;blockIdx.y<lanes;++blockIdx.y)
        for(blockIdx.x=0;blockIdx.x<n;++blockIdx.x)
            render_detail(base,plan,image,w,h,n,tick,up,down,clip);
}
extern "C" void cpu_field_detail(int lanes,const U8 *image, U16 *table,
    const U8 *old, U8 *next, U8 *contacts, int w,int h,int n,int s,int half,
    int groups,int freeze,int disconnect){
    for(blockIdx.y=0;blockIdx.y<lanes;++blockIdx.y)
        for(blockIdx.x=0;blockIdx.x<n;++blockIdx.x)
            field_detail(image,table,old,next,contacts,w,h,n,s,half,groups,freeze,disconnect);
}
extern "C" void cpu_history_detail(int lanes,const U8 *p,const U8 *o,U32 *hist,
    int w,int h,int n,int tick,int clip){
    for(blockIdx.y=0;blockIdx.y<lanes;++blockIdx.y)
        for(blockIdx.x=0;blockIdx.x<n;++blockIdx.x)
            history_detail(p,o,hist,w,h,n,tick,clip);
}
extern "C" void cpu_probe_detail(int lanes,const U16 *table,U32 *probes,int w,int h,int n,int s){
    for(blockIdx.y=0;blockIdx.y<lanes;++blockIdx.y)
        for(blockIdx.x=0;blockIdx.x<n;++blockIdx.x)
            probe_detail(table,probes,w,h,n,s);
}
extern "C" void cpu_compare_detail(int lanes,const U16 *table, const U8 *old,
    const U32 *hist, const U32 *probes, U32 *flags, U8 *pattern, int w, int h,
    int n, int s, int half, int clip, int ticks, int joint, int identical){
    for(blockIdx.y=0;blockIdx.y<lanes;++blockIdx.y)
        for(blockIdx.x=0;blockIdx.x<n;++blockIdx.x)
            compare_detail(table,old,hist,probes,flags,pattern,w,h,n,s,half,clip,ticks,joint,identical);
}
extern "C" void cpu_rows_detail(int lanes,const U32 *flags,const U8 *pattern,int *rows,int w,int h){
    for(int l=0;l<lanes;l++) for(int j=0;j<46;j++) for(int y=0;y<h;y++){
        int off=(l*h+y)*w, sum=0;
        for(int x=0;x<w;x++) sum+=item_detail(flags[off+x],pattern[off+x],j);
        rows[(l*46+j)*h+y]=sum;
    }
}
