// Host comparison. Enumerate the optional landing sites, then verify coverage.
// The device instead tries every next image for each non-singleton class.
#include <array>
#include <vector>
#include <cstdio>
#include <cassert>
#include <algorithm>
#include <cstring>
#include <fstream>
#include <string>
#include <omp.h>
#include "engine.cu"
using std::vector;
struct Relation {
    U who;
    unsigned short dirs[9];
    void add(int i, int j, U a, U b){
        if(a & 1){
            if(a & 2) dirs[i] |= (1u<<i);
            if(b & 2) dirs[i] |= (1u<<j);
        }
        if(b & 1){
            if(a & 2) dirs[j] |= (1u<<i);
            if(b & 2) dirs[j] |= (1u<<j);
        }
    }
    U sides() const {
        U a=0,b=0;
        for(U i=0;i<9;i++){
            if(dirs[i])a|=1u<<i;
            b|=dirs[i];
        }
        return (a<<9)|b;
    }
    U partition() const {
        U c=0;
        for(U i=0;i<9;i++){
            if(dirs[i] & (1u<<i))c|=1;
            if(dirs[i] & ~(1u<<i))c|=2;
        }
        return c;
    }
};
enum Event {ANY, PARTIAL, MULTIPLE, DIFFERENT, CLASS_CHANGE, SHARED_SPLIT, OPPOSITE, JOINT_ONLY, NUM};
static U flags(const vector<Relation> &a,U n){
    U bits=1u<<ANY;
    if(a.size()<n)bits|=1u<<PARTIAL;
    if(a.size()<2)return bits;
    bits|=1u<<MULTIPLE;
    bool different=false;
    for(U i=1;i<a.size();i++){
        if(std::memcmp(a[0].dirs,a[i].dirs,sizeof(a[i].dirs))!=0){
            different=true;break;
        }
    }
    if(!different)return bits;
    bits|=1u<<DIFFERENT;
    for(U i=0;i<a.size();i++)for(U j=0;j<i;j++){
        if(!std::memcmp(a[i].dirs,a[j].dirs,sizeof(a[i].dirs)))continue;
        U m=a[i].sides(), q=a[j].sides();
        if(m==q) bits |= 1u<<JOINT_ONLY;
        U d=m>>9, e=q>>9;
        if(d!=16 && POP(d)==1 && POP(e)==1 && __builtin_ctz(d)+__builtin_ctz(e)==8)
            bits |= 1u<<OPPOSITE;
        U c=a[i].partition(), f=a[j].partition();
        if(c!=f){
            bits|=1u<<CLASS_CHANGE;
            if(c+f==3)bits|=1u<<SHARED_SPLIT;
        }
    }
    return bits;
}

struct Row {
    U id=0, legal=0, groups=0, many=0, largest=0;
    W totals[NUM]={};
    W first[NUM];
    W size[64]={};
    W paths=0, visits=0;
    Row(){std::fill(first,first+NUM,~0ULL);}
};
struct Scratch {
    vector<vector<Relation>> at;
    vector<U> hits;
    Scratch():at(65536){}
    void member(U x,U m,U index,W supports,Row &stats){
        while(supports){
            int t=__builtin_ctzll(supports), i=0;
            supports&=supports-1;
            while((i+1)*(i+2)/2<=t)i++;
            int j=t-i*(i+1)/2;
            U a=move16(x,i)&m,b=move16(x,j)&m;
            U u=move16(a,8-i),v=move16(b,8-j);
            assert(a && b && (u|v)==x && (a|b)==m);
            U may=move16(a,i)|move16(b,j);
            U must=move16(a&~b,i)|move16(b&~a,j)
                  |move16(move16(u&~v,i),i)|move16(move16(v&~u,j),j);
            if(i==j)must=may;
            U optional=may&~must;
            stats.visits+=1ULL<<POP(optional);
            U s=optional;
            do{
                U y=must|s;
                U c=a&move16(y,8-i), d=b&move16(y,8-j);
                if(c && d && (c|d)==m && (move16(c,8-i)|move16(d,8-j))==x
                                     && (move16(c,i)|move16(d,j))==y){
                    auto &records=at[y];
                    if(records.empty()) hits.push_back(y);
                    if(records.empty() || records.back().who!=index)
                        records.push_back(Relation{index,{}});
                    records.back().add(i,j,c,d);
                }
                if(!s)break;
                s=(s-1)&optional;
            }while(true);
        }
    }
    void group(U m,U pos,const vector<U> &xs,Row &stats){
        W supports=inspect_prefix(xs[0],m).choices&((1ULL<<45)-1);
        assert(supports);
        for(U i=0;i<xs.size();i++)
            member(xs[i],m,i,supports,stats);
        for(U y:hits){
            auto &r=at[y];
            stats.paths+=r.size();
            U f=flags(r,xs.size());
            while(f){
                U j=__builtin_ctz(f);
                stats.totals[j]++;
                stats.first[j]=std::min(stats.first[j],(W(pos)<<16)|y);
                f&=f-1;
            }
            r.clear();
        }
        hits.clear();
    }
};
static U get(std::ifstream &f){U x=0;f.read((char*)&x,4);assert(f);return x;}
int main(int argc,char **argv){
    assert(argc==6);
    U start=std::stoul(argv[2]), end=std::stoul(argv[3]);
    assert(start<end && end<=16384);
    // File grid begins at middle index zero.
    std::ifstream f(argv[1],std::ios::binary);
    assert(f);
    vector<vector<vector<U>>> source(end-start);
    vector<Row> rows(end-start);
    for(U k=0;k<end;k++){
        U legal=get(f), count=get(f);
        if(k>=start){
            Row &r=rows[k-start];r.id=k;r.legal=legal;r.groups=count;
            source[k-start].resize(count);
        }
        for(U q=0;q<count;q++){
            U n=get(f);assert(n>=2);
            if(k<start){f.seekg(4*n,std::ios::cur);continue;}
            auto &v=source[k-start][q];
            v.resize(n);f.read((char*)v.data(),4*n);assert(f);
        }
    }
    std::ofstream out(argv[4]);
    U stride=std::stoul(argv[5]);
    assert(out && stride);
    vector<Scratch> buffers(omp_get_max_threads());
    for(U k=start;k<end;k+=stride){
        U last=std::min(k+stride,end);
        #pragma omp parallel for schedule(dynamic,1)
        for(U l=k;l<last;l++){
            auto &runner=buffers[omp_get_thread_num()];
            Row &r=rows[l-start]; auto &v=source[l-start];
            for(U j=0;j<v.size();j++){
                U sz=v[j].size();
                r.largest=std::max(sz,r.largest);
                r.many+=sz;
                assert(sz<64);
                ++r.size[sz];
                runner.group(middle(l),j,v[j],r);
            }
        }
        for(U l=k;l<last;l++){
            Row &r=rows[l-start];
            out<<r.id<<' '<<r.legal<<' '<<r.groups<<' '<<r.many<<' '<<r.largest;
            for(W n:r.totals)out<<' '<<n;
            for(W n:r.first)out<<' '<<(n==~0ULL?-1LL:(long long)n);
            out<<' '<<r.paths<<' '<<r.visits;
            for(int i=2;i<64;i++)if(r.size[i])out<<' '<<i<<'='<<r.size[i];
            out<<'\n';
        }
        out.flush();assert(out);
    }
}
