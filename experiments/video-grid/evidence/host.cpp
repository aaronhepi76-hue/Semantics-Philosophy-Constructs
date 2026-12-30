// Offline host build. No part of the device is required for this validation.
#include <vector>
#include <tuple>
#include <string>
#include <fstream>
#include <algorithm>
#include <cstdlib>
#include <cstdio>
#include <cassert>
#include <cstring>
#include <omp.h>
#include "engine.cu"
using std::vector;
struct Batch {
    U valid=0;
    vector<vector<U>> groups;
};
static Batch scan(U id){
    vector<std::pair<Report,U>> rows;
    U m=middle(id);
    for(U x=0;x<65536;x++){
        Report r=inspect_prefix(x,m);
        if(r.choices) rows.emplace_back(r,x);
    }
    std::sort(rows.begin(),rows.end(),[](auto &a,auto &b){
        auto &r=a.first, &s=b.first;
        return std::tie(r.choices,r.number,r.edges,a.second)
             < std::tie(s.choices,s.number,s.edges,b.second);
    });
    Batch out;
    out.valid=rows.size();
    for(U j=0,k=0;j<rows.size();j=k){
        for(k=j+1;k<rows.size()&&equal_report(rows[j].first,rows[k].first);k++){}
        if(k>j+1){
            vector<U> item;
            for(U i=j;i<k;i++)item.push_back(rows[i].second);
            out.groups.emplace_back(std::move(item));
        }
    }
    std::sort(out.groups.begin(),out.groups.end());
    return out;
}
static void wr(std::ofstream &o,U x){o.write(reinterpret_cast<char*>(&x),sizeof(x));}
static void prefix(U begin,U end,const char *name){
    assert(begin<end && end<=16384);
    vector<Batch> rows(end-begin);
    #pragma omp parallel for schedule(dynamic,1)
    for(U i=begin;i<end;i++)rows[i-begin]=scan(i);
    std::ofstream out(name,std::ios::binary);
    W legal=0, multi=0, classes=0;
    U largest=0;
    for(auto &r:rows){
        wr(out,r.valid);wr(out,r.groups.size());
        legal+=r.valid;classes+=r.groups.size();
        for(auto &g:r.groups){
            wr(out,g.size());
            multi+=g.size();largest=std::max(largest,(U)g.size());
            for(U x:g)wr(out,x);
        }
    }
    out.close();
    assert(out);
    std::printf("Middle range [%u,%u), %llu legal, %llu in %llu nontrivial groups, largest %u\n",
                begin,end,legal,multi,classes,largest);
}
int main(int argc,char**argv){
    if(argc==5 && std::string(argv[1])=="prefix"){
        prefix(std::stoul(argv[2]),std::stoul(argv[3]),argv[4]);return 0;
    }
    return 2;
}
