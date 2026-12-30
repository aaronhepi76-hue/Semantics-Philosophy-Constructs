// Exact two-exposure search. Grants: fully measured h by w rectangle, arbitrary
// exterior, arbitrary sets of contributing paths using at most k
// velocities. Compare legal films against all k-sets using one eligible v.
// A positive answer refutes universal single-request sufficiency. A negative
// answer requires exhaustion for every v and every possible supporting H.
// Before search: the interior bound alone leaves m>=k−1 for k=5,6 and
// m>=k for k=7,8. Search makes no assumption on the arrangement of lights.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
using U=uint64_t;
int h,w,k,n,v,H;
constexpr int all=511;
int count(int m){return __builtin_popcount((unsigned)m);}
int first(int m){return __builtin_ctz((unsigned)m);}
U bit(int i){return U(1)<<i;}
struct Film{ U on[2]{},off[2]{}; };
struct Choice{
   U p,q,b; int t; // center p at t, one supported light q at 1−t, dark sites b at 1−t
   bool ok(const Film& f)const{
      return !(p&f.off[t]) && !(q&f.off[1-t]) && !(b&f.on[1-t]);
   }
   bool done(const Film& f)const{
      return (p&f.on[t]) && !(b&~f.off[1-t]);
   }
   Film apply(Film f)const{
      f.on[t]|=p; f.on[1-t]|=q; f.off[1-t]|=b; return f;
   }
};
struct Req{int J; vector<Choice> ways;};
vector<Req> req;
U nextsite[2][64][9]; // zero exactly when outside
int leave[2][64];
void init(){
   for(int t=0;t<2;t++)for(int i=0;i<n;i++){
      leave[t][i]=0;
      for(int a=0;a<9;a++){
         int y=i/w+(1-2*t)*(a/3-1), x=i%w+(1-2*t)*(a%3-1);
         bool out=y<0||x<0||y>=h||x>=w;
         nextsite[t][i][a]=out?0:bit(y*w+x);
         if(out)leave[t][i]|=1<<a;
      }
   }
}
void setup(){
   req.clear();
   for(int J=1;J<=all;J++)if(count(J)==k && (J>>v&1)){
      req.push_back({J,{}});
      for(int t=0;t<2;t++)for(int i=0;i<n;i++)if(!(leave[t][i]&J)){
         U b=0;
         for(int m=J;m;m&=m-1)b|=nextsite[t][i][first(m)];
         int M=H&~J;
         // One exterior path is sufficient. There is no need to choose a second target.
         if(leave[t][i]&M){ M=leave[t][i]&M; M&=-M; }
         for(int m=M;m;m&=m-1)
            req.back().ways.push_back({bit(i),nextsite[t][i][first(m)],b,t});
      }
   }
   stable_sort(req.begin(),req.end(),[](const Req&a,const Req&b){return a.ways.size()<b.ways.size();});
}
Film answer;
int mark;
bool accept(const Film& f){
   // The union of all H-paths avoiding specified dark sites is a completion
   // which maximizes both light sets. Check the old AND new mark on this union.
   Film a{};
   for(int t=0;t<2;t++)for(int i=0;i<n;i++)if(!(f.off[t]&bit(i))){
      for(int m=H;m;m&=m-1)if(!(nextsite[t][i][first(m)]&f.off[1-t])){
         a.on[t]|=bit(i);break;
      }
   }
   for(int i=0;i<n;i++)if((a.on[0]&bit(i)) && !(nextsite[0][i][v]&~a.on[1])){
      mark=i;answer=a;return true;
   }
   return false;
}
unsigned long long nodes=0;
bool dfs(const Film& f){
   nodes++;
   const Req* best=nullptr;
   int cap=99999;
   for(const auto& r:req){
      int c=0;
      for(const auto& a:r.ways){
         if(a.done(f)){c=cap;break;}
         if(a.ok(f)&&++c>=cap)break;
      }
      if(!c)return false;
      if(c<cap){best=&r;cap=c;}
   }
   if(!best)return accept(f);
   for(const auto& a:best->ways)if(a.ok(f)&&dfs(a.apply(f)))return true;
   return false;
}
// Independent positive check by constructing every path which fits the
// printed film. Include origins one site beyond every side.
U site(int y,int x){return y>=0&&x>=0&&y<h&&x<w?bit(y*w+x):0;}
bool fits(int palette){
   U X=answer.on[0],Y=answer.on[1],A=0,B=0;
   for(int dy=-1;dy<=1;dy++)for(int dx=-1;dx<=1;dx++){
      if(!(palette & (1 << (3*(dy+1)+dx+1))))continue;
      for(int y=-1;y<=h;y++)for(int x=-1;x<=w;x++){
         U p=site(y,x),q=site(y+dy,x+dx);
         if((p & ~X)||(q & ~Y))continue;
         A|=p;
         B|=q;
      }
   }
   return X==A&&Y==B;
}
void verify(){
   U q=site(mark/w+v/3-1,mark%w+v%3-1);
   if(!(bit(mark)&answer.on[0])||(q & ~answer.on[1])||!fits(H))abort();
   for(int J=0;J<=all;J++)if(count(J)<=k&&(J>>v&1)&&fits(J))abort();
}
// H is a velocity bit mask. Velocities and mark are in row-major order
// from zero, with velocity 0 = (-1,-1) and 4 = (0,0). No symmetry cuts.
bool run(int height,int width,int budget){
   h=height;w=width;k=budget;n=h*w;
   init();nodes=0;int cases=0;
   for(v=0;v<9;v++)for(H=1;H<=all;H++)if(count(H)==k&&!(H>>v&1)){
      setup();cases++;
      if(dfs({})){
         verify();
         printf("%d %d k=%d YES v=%d H=%d mark=%d cases=%d nodes=%llu\n",h,w,k,v,H,mark,cases,nodes);
         for(int y=0;y<h;y++){
            for(int t=0;t<2;t++){
               for(int x=0;x<w;x++)putchar(answer.on[t]&bit(y*w+x)?'#':'.');
               if(t==0)putchar(' ');
            }puts("");
         }return true;
      }
   }
   printf("%d %d k=%d NO cases=%d nodes=%llu\n",h,w,k,cases,nodes);
   return false;
}
int main(int argc,char**argv){
   if(argc==1){
      struct Case{int a,b,c; bool expected;};
      const Case checks[]={
         {3,5,5,false},{3,6,5,true},{4,4,5,true},
         {3,6,6,false},{4,4,6,false},{3,7,6,true},{4,5,6,true},
         {3,8,7,false},{4,5,7,false},{3,9,7,true},{4,6,7,true},{5,5,7,true},
         {3,9,8,false},{4,6,8,false},{3,10,8,true},{4,7,8,true},{5,5,8,true}
      };
      for(auto c:checks)if(run(c.a,c.b,c.c)!=c.expected)return 1;
      return 0;
   }
   if(argc!=4)return 2;
   int a=atoi(argv[1]),b=atoi(argv[2]),c=atoi(argv[3]);
   if(a<1||a>64||b<1||b>64/a||c<1||c>8)return 2;
   run(a,b,c);
}
