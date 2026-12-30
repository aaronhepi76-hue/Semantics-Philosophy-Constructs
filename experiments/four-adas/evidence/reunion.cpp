// Fixed comparisons from agenda/four-adas-copies.md at ba58d4a.
// Time t is the cut after t simultaneous updates. Sites are in ascending order.
// Compile with g++ -std=c++17 -Wall -Wextra -pedantic -O2 reunion.cpp -o reunion
#include <algorithm>
#include <array>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

using namespace std;
using Rule = array<int,8>;
template<size_t N> using State = array<int,N>;

Rule decode(int table) {
    Rule b{};
    for (int& entry: b) { entry = table % 4; table /= 4; }
    return b;
}
template<size_t N>
string readout(const State<N>& state) {
    string result;
    for (int s: state) result += char('0'+s);
    return result;
}
template<size_t N>
State<N> step(const Rule& b, const State<N>& s, bool fourthIsA) {
    State<N> next{};
    for (size_t i=0; i<N; ++i) {
        const int incoming = s[(i+N-1)%N] / 2;
        const int row = 2*s[i] + incoming;
        const bool isA = i==0 || (i==4 && fourthIsA);
        next[i] = b[row] ^ int(isA && row == 7);
    }
    return next;
}
enum class Variant { ref, once, lasting };
template<size_t N>
struct Path {
    vector<State<N>> states;
    int mu, period;
    Path(const Rule& b, Variant variant) {
        State<N> state{};
        state.fill(3);
        states.push_back(state);
        state = step(b,state,variant==Variant::ref);
        map<State<N>,int> seen;
        // The first update has happened. Use the fixed subsequent map from here.
        for (int t=1; ; ++t) {
            const auto result = seen.emplace(state,t);
            if (!result.second) {
                mu = result.first->second;
                period = t-mu;
                break;
            }
            states.push_back(state);
            state = step(b,state,variant!=Variant::lasting);
        }
    }
    const State<N>& at(int t) const {
        const int j = (t<mu) ? t : mu+(t-mu)%period;
        return states.at(j);
    }
};
bool equalHalves(const State<8>& x) {
    return equal(x.begin(),x.begin()+4,x.begin()+4);
}
int table;
void require(bool ok, const string& reason) {
    if (!ok) throw runtime_error("table " + to_string(table) + " " + reason);
}
void verifyControl(const Path<4>& four, const Path<8>& eight) {
    require(four.mu==eight.mu && four.period==eight.period, "control recurrence");
    for (int t=0; t<=eight.mu+eight.period; ++t) {
        const auto& a = four.at(t);
        const auto& b = eight.at(t);
        require(equalHalves(b) && equal(a.begin(),a.end(),b.begin()), "control state");
    }
}
struct Finding {
    int reunion=-1, first=-1, after=-1, phase=-1;
    bool recurring=false, someLoopAgreement=false;
    string change() const { return recurring ? "recurring" : first==-1 ? "never" : "finite"; }
    string cycle() const { return phase<0 ? "different" : phase>0 ? "shifted" : "aligned"; }
};
Finding compare(const Path<8>& ref, const Path<8>& d, bool once) {
    Finding f;
    for (int i=0; i<8; ++i) {
        require((ref.at(1)[i]^d.at(1)[i]) == int(i==4), "first change");
    }
    for (int t=1; t<6; ++t)
        require(equal(ref.at(t).begin(),ref.at(t).begin()+4,d.at(t).begin()),"first half before t=6");
    int lastDisagreement=0;
    for (int t=1; t<d.mu+d.period; ++t) {
        if (!equalHalves(d.at(t))) lastDisagreement=t;
        else if (t>=d.mu) f.someLoopAgreement=true;
    }
    if (lastDisagreement<d.mu) f.reunion = lastDisagreement+1;
    const int joint = max(d.mu,ref.mu);
    const int end = joint + lcm(d.period,ref.period);
    // Include the repeated pair to cover a strict post-reunion test if reunion
    // happens exactly at the start of the joint cycle.
    for (int t=1; t<=end; ++t) {
        if (once && equalHalves(d.at(t)))
            require(f.reunion>0 && f.reunion<=t, "split after restored equality");
        if (d.at(t)[0]/2 != ref.at(t)[0]/2) {
            if (f.first<0) f.first=t;
            if (f.reunion>0 && t>f.reunion && f.after<0) f.after=t;
            if (t>=joint) f.recurring=true;
        }
        if (once && f.reunion>0 && f.reunion<6 && t>=f.reunion)
            require(d.at(t)==ref.at(t), "early restored reunion failed to match reference");
    }
    // A phase p means disturbed(t) = reference(t+p) throughout the eventual
    // full cycle. Verify the entire ordered cycle, including for lasting B.
    if (d.period==ref.period) {
        for (int p=0; p<ref.period; ++p) {
            if (d.at(joint)!=ref.at(joint+p)) continue;
            bool matches=true;
            for (int t=joint; t<joint+ref.period; ++t)
                if (d.at(t)!=ref.at(t+p)) { matches=false; break; }
            if (matches) f.phase=p;
            break; // every state in a full cycle occurs exactly once
        }
    }
    require(f.phase<0 || f.reunion>0, "same cycle without reunion");
    require(f.phase!=0 || !f.recurring, "aligned cycle with recurring difference");
    require(f.first<0 || f.first>=6, "changed before t=6");
    require(f.reunion<0 || !f.recurring || f.after>0,"missing post-reunion recurrence");
    if (once && f.reunion>0 && f.first>f.reunion)
        require(f.first>=7, "first change later than reunion before t=7");
    if (table==51) {
        require(readout(d.at(1))=="10000000" && readout(d.at(2))=="33333333", "51 start");
        require(readout(d.at(3))==(once?"10001000":"10000000"),"51 intervention");
        require(once ? f.reunion==2 : f.reunion<0 && f.someLoopAgreement,"51 reunion");
    }
    return f;
}
struct Event {
    int count=0, firstTable=-1, earliest=-1, earliestTable=-1;
    void add(int time=-1) {
        if (!count++) firstTable=table;
        if (time>=0 && (earliest<0 || time<earliest)) {
            earliest=time;
            earliestTable=table;
        }
    }
};
struct Totals {
    map<string,Event> entries;
    Totals() {
        for (string c: {"never","finite","recurring"}) {
            for (string group: {"all","reunion","no_reunion","strictly_after","first_strictly_after"}) {
                entries[group+"/"+c];
                if (group=="reunion" || group=="strictly_after" || group=="first_strictly_after")
                    for (string phase: {"aligned","shifted","different"})
                        entries[group+"/"+c+"/"+phase];
            }
        }
        entries["intermittent_equality_on_loop"];
    }
    void add(const Finding& f) {
        const string c=f.change();
        auto record = [&](const string& group, int when) {
            entries[group].add(when);
            entries[group+"/"+c].add(when);
            entries[group+"/"+c+"/"+f.cycle()].add(when);
        };
        entries["all/"+c].add(f.first);
        if (f.first>0) entries["any_change"].add(f.first);
        if (f.reunion<0) {
            entries["no_reunion/"+c].add(f.first);
            if (f.someLoopAgreement) entries["intermittent_equality_on_loop"].add();
            return;
        }
        record("reunion",f.reunion);
        if (f.after>0) record("strictly_after",f.after);
        if (f.first>f.reunion) record("first_strictly_after",f.first);
    }
    void print(const string& label) const {
        cout << label << "\ncategory\tcount\tfirst_table\tearliest_time\tearliest_table\n";
        for (const auto& item:entries) {
            const auto& e=item.second;
            cout << item.first << '\t' << e.count << '\t' << e.firstTable << '\t'
                 << e.earliest << '\t' << e.earliestTable << '\n';
        }
    }
};
void trace(int n,const string& name,Variant variant) {
    const auto b=decode(n);
    Path<8> ref(b,Variant::ref), d(b,variant);
    const int end=max(ref.mu,d.mu)+lcm(ref.period,d.period);
    cout << "table " << n << ' ' << name << " ref_mu,period=" << ref.mu << ',' << ref.period
         << " disturbed_mu,period=" << d.mu << ',' << d.period << "\nt\tref\tdisturbed\tequal_halves\tdifferent_act\n";
    for (int t=0; t<=end; ++t) {
        const auto& r=ref.at(t);
        const auto& s=d.at(t);
        cout << t << '\t' << readout(r) << '\t' << readout(s) << '\t'
             << equalHalves(s) << '\t' << (r[0]/2!=s[0]/2) << '\n';
    }
}
int main(int argc,char** argv) {
    if (argc>1) {
        for (int i=1; i<argc; ++i) {
            const int n=stoi(argv[i]);
            trace(n,"once",Variant::once);
            trace(n,"lasting",Variant::lasting);
        }
        return 0;
    }
    ofstream file("cases.tsv");
    file.exceptions(ios::failbit | ios::badbit);
    file << "table\tmode\tref_mu\tref_period\td_mu\td_period\treunion\tfirst\tfirst_after\tchange\tphase\tany_loop_equality\n";
    Totals once,lasting;
    for (table=0; table<65536; ++table) {
        const auto b=decode(table);
        const Path<4> four(b,Variant::ref);
        const Path<8> ref(b,Variant::ref);
        verifyControl(four,ref);
        for (Variant mode:{Variant::once,Variant::lasting}) {
            const bool single=mode==Variant::once;
            const Path<8> d(b,mode);
            const auto f=compare(ref,d,single);
            (single ? once : lasting).add(f);
            file << table << '\t' << (single?"once":"lasting") << '\t' << ref.mu << '\t' << ref.period << '\t'
                 << d.mu << '\t' << d.period << '\t' << f.reunion << '\t' << f.first << '\t' << f.after << '\t'
                 << f.change() << '\t' << f.phase << '\t' << f.someLoopAgreement << '\n';
        }
    }
    file.close();
    cout << "controls passed " << table << "\n";
    once.print("once");
    lasting.print("lasting");
}
