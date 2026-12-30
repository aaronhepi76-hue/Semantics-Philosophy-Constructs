// Cross-check the same cases using a packed transition and the first repeat
// of the joint pair. No separate single-run cycles enter the classification.
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <string>
#include <unordered_map>
#include <vector>
using U = std::uint32_t;
U step(U table,U state,bool both) {
    U triplets=(state<<1)|(state>>15), y=0;
    for (int bit=0; bit<16; bit+=2) {
        U row=(triplets>>bit)&7;
        U value=(table>>(2*row))&3;
        if (row==7 && (bit==0 || (bit==8 && both))) value^=1;
        y|=value<<bit;
    }
    return y;
}
bool alike(U x) { return (x&255)==(x>>8); }
int main() {
    std::ifstream in("cases.tsv");
    std::string header, mode, change;
    std::getline(in,header);
    for (U index=0; index<131072; ++index) {
        U n;
        int rm,rp,dm,dp,reunion,first,after,phase,any;
        in >> n >> mode >> rm >> rp >> dm >> dp >> reunion >> first >> after >> change >> phase >> any;
        bool once=(index%2==0);
        if (!in || n!=index/2 || mode!=(once?"once":"lasting")) return 1;
        std::vector<U> a{65535}, b{65535};
        std::unordered_map<U,int> seen;
        int start=0,end=0;
        for(int t=1; ; ++t) {
            a.push_back(step(n,a.back(),true));
            b.push_back(step(n,b.back(),once && t>1));
            auto result=seen.emplace((a.back()<<16)|b.back(),t);
            if (!result.second) {
                start=result.first->second;
                end=t;
                break;
            }
        }
        auto diff=[&](int t) { return ((a[t]^b[t])&2)!=0; };
        int eq=-1, earliest=-1,later=-1,offset=-1;
        bool recurring=false, agreement=false;
        for (int t=end;t>0;--t) {
            if (alike(b[t])) {
                if (t>=start) agreement=true;
            } else if (t>=start) { eq=-1; break; }
            else { eq=t+1; break; }
        }
        for (int t=start;t<end;++t) if (alike(b[t])) agreement=true;
        for (int t=end;t>0;--t) {
            if (!diff(t)) continue;
            earliest=t;
            if (t>=start) recurring=true;
            if (eq>=0 && t>eq) later=t;
        }
        if (eq>=0) {
            for (int k=start;k<end;++k) if (a[k]==b[start]) {
                offset=k-start;
                for (int j=start;j<end;++j) {
                    int i=j+offset;
                    if (i>=end) i-=end-start;
                    if (a[i]!=b[j]) { offset=-1; break; }
                }
                break;
            }
        }
        if (start!=std::max(rm,dm) || end-start!=std::lcm(rp,dp)
            || reunion!=eq || first!=earliest || after!=later || phase!=offset || any!=agreement
            || change!=(recurring?"recurring":(earliest<0?"never":"finite"))) {
            std::cerr << "mismatch " << n << ' ' << mode << '\n';
            return 2;
        }
    }
    if (in >> header) return 3;
    std::cout << "131072 joint repeats verified, including reunion, first, strict post-reunion, phase and loop agreement\n";
}
