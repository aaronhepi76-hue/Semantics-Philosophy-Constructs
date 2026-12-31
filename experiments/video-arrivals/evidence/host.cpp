// Serial host version for CPU comparisons. Compile via host.py.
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
    const U8 *old, U8 *next, U8 *contacts, U8 *delivered, int w,int h,int n,int s,int half,
    int groups,int freeze,int disconnect){
    for(blockIdx.y=0;blockIdx.y<lanes;++blockIdx.y)
        for(blockIdx.x=0;blockIdx.x<n;++blockIdx.x)
            field_detail(image,table,old,next,contacts,delivered,w,h,n,s,half,groups,freeze,disconnect);
}
extern "C" void cpu_history_detail(int lanes,const U8 *p,const U8 *o,U32 *hist, U32 *alt,
    const U8 *delivered, U16 *arrivals,
    int w,int h,int n,int tick,int clip,int s){
    for(blockIdx.y=0;blockIdx.y<lanes;++blockIdx.y)
        for(blockIdx.x=0;blockIdx.x<n;++blockIdx.x)
            history_detail(p,o,hist,alt,delivered,arrivals,w,h,n,tick,clip,s);
}
extern "C" void cpu_probe_detail(int lanes,const U16 *table,U32 *probes,int w,int h,int n,int s){
    for(blockIdx.y=0;blockIdx.y<lanes;++blockIdx.y)
        for(blockIdx.x=0;blockIdx.x<n;++blockIdx.x)
            probe_detail(table,probes,w,h,n,s);
}
extern "C" void cpu_compare_detail(int lanes,const U16 *table, const U8 *old,
    const U32 *hist, const U32 *alt, const U16 *arrivals, const U32 *probes, U32 *flags, U32 *extra, U8 *pattern, int w, int h,
    int n, int s, int half, int clip, int ticks, int joint, int identical){
    for(blockIdx.y=0;blockIdx.y<lanes;++blockIdx.y)
        for(blockIdx.x=0;blockIdx.x<n;++blockIdx.x)
            compare_detail(table,old,hist,alt,arrivals,probes,flags,extra,pattern,w,h,n,s,half,clip,ticks,joint,identical);
}
extern "C" void cpu_guard_detail(int lanes,const U8 *pulse,const U8 *contacts,
    const U32 *probes,U32 *problem,int n,int w,int h,int s,int colour,int t){
    for(blockIdx.y=0;blockIdx.y<lanes;++blockIdx.y)
        for(blockIdx.x=0;blockIdx.x<n;++blockIdx.x)
            guard_detail(pulse,contacts,probes,problem,n,w,h,s,colour,t);
}
extern "C" void cpu_rows_detail(int lanes,const U32 *flags,const U32 *extra,const U8 *pattern,int *rows,int w,int h){
    for(int l=0;l<lanes;l++) for(int j=0;j<132;j++) for(int y=0;y<h;y++){
        int off=(l*h+y)*w, sum=0;
        for(int x=0;x<w;x++) sum+=item_detail(flags[off+x],extra[off+x],pattern[off+x],j);
        rows[(l*132+j)*h+y]=sum;
    }
}
