// Direct scan with the same functions that are compiled into the device.
// Checks the logic on a CPU, without simulating a GPU scheduler.
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <cstdio>
#include <vector>
#include <string>
#include <omp.h>
#include "engine.cu"
static U rd(std::ifstream &f){U v=0;f.read((char*)&v,4);assert(f);return v;}
using Groups=std::vector<std::vector<U>>;
struct Counts {
    W events[8]={}, least[8];
    Counts(){std::fill(least,least+8,~0ULL);}
};
static Counts scan(U mid,const Groups &groups){
    Counts row;
    W future[65536];
    U m=middle(mid);
    for(U y=0;y<65536;y++)future[y]=reverse_pairs(inspect_prefix(y,m).choices);
    for(U i=0;i<groups.size();i++){
        auto &xs=groups[i];
        W supports=inspect_prefix(xs[0],m).choices&low45;
        for(U y=0;y<65536;y++){
            W both=future[y]&supports;
            if(!both)continue;
            U flags=classify(xs.data(),xs.size(),m,y,both);
            while(flags){
                U j=FIRST32(flags);flags&=flags-1;
                ++row.events[j];row.least[j]=std::min(row.least[j],(W(i)<<16)|y);
            }
        }
    }
    return row;
}

int main(int argc,char **argv){
    assert(argc==5);
    U start=std::stoul(argv[2]),end=std::stoul(argv[3]);assert(start<end&&end<=16384);
    std::ifstream f(argv[1],std::ios::binary);assert(f);
    std::ofstream out(argv[4]);assert(out);
    const U period=32;
    for(U lo=0;lo<end;lo+=period){
        U hi=std::min(end,lo+period);
        std::array<Groups,period> batch;
        std::array<Counts,period> results;
        for(U i=lo;i<hi;i++){
            rd(f);U q=rd(f);
            for(U j=0;j<q;j++){
                U n=rd(f);assert(n>=2);
                if(i<start){f.seekg(n*4,std::ios::cur);continue;}
                auto &g=batch[i-lo].emplace_back(n);
                f.read((char*)g.data(),4*n);assert(f);
            }
        }
        U first=std::max(start,lo);
        if(first>=hi)continue;
        #pragma omp parallel for schedule(dynamic,1)
        for(U i=first;i<hi;i++)results[i-lo]=scan(i,batch[i-lo]);
        for(U i=first;i<hi;i++){
            auto &r=results[i-lo];
            out<<i;
            for(W n:r.events)out<<' '<<n;
            for(W n:r.least)out<<' '<<(n==~0ULL?-1LL:(long long)n);
            out<<'\n';
        }
        out.flush();assert(out);
    }
}
