// Optional companion to verify_followups.py. See the paper for the domain.
// Build with g++ -O3 -std=c++17 verify_fast.cpp -o verify_fast
// Usage: python verify_followups.py --native ./verify_fast
// One case per line: method (R, Q, B, W), case, bound, s, t, s+t exponents.
// H rows list hits. Each D row gives case, bound, hits, stored and scanned
// tuple counts (method Q counts candidate remainders in the last column).
// W uses GCC/Clang 128-bit integers for single-square equations up to 2^96-1.
// A base is then at most 2^48, so the gcd uses 64-bit operands.
// Every integer operation in the search is exact. Floating point is only
// used for the choice of partition in method B. Fail closed on overflow
// bounds, invalid inputs or insufficient memory. No network or data files.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <limits>
#include <numeric>
#include <stdexcept>
#include <vector>
#include <string>
using namespace std;

namespace regular {
// Enumerate all primitive indecomposable mixed powers with common value <= M.
// Input: case, M, left count, right count, then the ordered exponent lists.
// Output: one 'H' row per representation and one 'D' row on finishing a case.
// C++17, one thread. No dependency on the search application or its database.
using I = int64_t;
static constexpr int SLOTS=9;
static constexpr I CAP=10000000000000LL;
struct Node {I sum; int code, next;};
struct Case {
 int id,s,t,m;
 I M;
 array<int,SLOTS> e{},b{},root{};
 array<vector<I>,SLOTS> powers;
 vector<int> left,right;
 vector<Node> nodes;
 vector<int> head;
 I planned_l=0,planned_r=0,scanned=0;
 int hits=0;
 static I ipow(int a,int k,I cap) {
   I z=1;
   for(int i=0;i<k;i++) {
     if(z>cap/a) return cap+1;
     z*=a;
   }
   return z;
 }
 void precompute(){
   m=s+t;
   if(s<1||t<1||m>SLOTS||M<1||M>CAP) throw runtime_error("input bound");
   for(int i=0;i<m;i++) {
     if(!(cin>>e[i])||e[i]<2||e[i]>64) throw runtime_error("exponent");
     for(int j=0;j<i;j++) if(e[i]==e[j]) throw runtime_error("repeated exponent");
     int a=1,z=3162278;
     while(z-a>1) {
       int v=(a+z)/2;
       if(ipow(v,e[i],M)<=M) a=v; else z=v;
     }
     root[i]=a;
     powers[i].resize(a+1);
     for(int v=1;v<=a;v++)powers[i][v]=ipow(v,e[i],M);
   }
   I best=INT64_MAX;
   for(int mask=1;mask+1<(1<<m);mask++) {
     I L=1,R=1;
     for(int i=0;i<m;i++) {
       if(mask>>i&1)L=min<I>(3000001,L*root[i]);
       else R=min<I>(25000001,R*root[i]);
     }
     if(L>3000000||R>25000000||3*L+R>=best)continue;
     best=3*L+R;planned_l=L;planned_r=R;
     left.clear();right.clear();
     for(int i=0;i<m;i++)(mask>>i&1?left:right).push_back(i);
   }
   if(best==INT64_MAX)throw runtime_error("case exceeds scoped verifier");
   nodes.reserve(planned_l);
   size_t w=1;while(w<2*size_t(planned_l))w*=2;
   head.assign(w,-1);
 }
 size_t bin(I x)const{
   uint64_t v=x;
   v=(v^(v>>31))*0xd6e8feb86659fd93ULL;
   return (v^(v>>32))&(head.size()-1);
 }
 void store(int pos, I sum,int code){
   if(pos==(int)left.size()){
     auto &h=head[bin(sum)];
     nodes.push_back({sum,code,h});h=int(nodes.size()-1);
     return;
   }
   int i=left[pos];
   for(int a=1;a<=root[i];a++)
     store(pos+1,sum+(i<s?1:-1)*powers[i][a],code*root[i]+a-1);
 }
 void verify(int code) {
   for(auto it=left.rbegin();it!=left.rend();++it){
     int i=*it;b[i]=code%root[i]+1;code/=root[i];
   }
   I x=0,y=0;
   int g=0;
   for(int i=0;i<m;i++){
     g=gcd(g,b[i]);
     (i<s?x:y)+=powers[i][b[i]];
   }
   if(x!=y||code) throw runtime_error("corrupt match");
   if(x>M||g!=1)return;
   for(int mask=1;mask+1<(1<<m);mask++) {
     I subtotal=0;
     for(int i=0;i<m;i++)if(mask>>i&1)subtotal+=(i<s?1:-1)*powers[i][b[i]];
     if(subtotal==0)return;
   }
   cout<<"H "<<id<<" "<<x;
   for(int i=0;i<m;i++) cout<<" "<<b[i];
   cout<<"\n";hits++;
 }
 void scan(int pos,I need){
   if(pos==(int)right.size()){
     scanned++;
     for(int j=head[bin(need)];j!=-1;j=nodes[j].next)
       if(nodes[j].sum==need)verify(nodes[j].code);
     return;
   }
   int i=right[pos];
   for(int a=1;a<=root[i];a++){
     b[i]=a;
     scan(pos+1,need+(i<s?-1:1)*powers[i][a]);
   }
 }
 void run(){
   precompute();store(0,0,0);scan(0,0);
   if((I)nodes.size()!=planned_l||scanned!=planned_r)throw runtime_error("incomplete");
   cout<<"D "<<id<<" "<<M<<" "<<hits<<" "<<planned_l<<" "<<planned_r<<"\n";
 }
};
} // regular

namespace square {
// Independent verifier for cases with one square. C++17. No search-engine code.
using U=uint64_t;
static constexpr int K=9,F=256*3*5*7,G=11*13*17*19;
static array<unsigned char,F> smallQR{};
static array<unsigned char,G> otherQR{};
static U isqrt_exact(U x){
 if(x<2)return x;
 int bits=0;
 for(U v=x;v>0;v>>=1)++bits;
 U a=U(1)<<((bits+1)/2);
 for(;;){
  U b=(a+x/a)/2;
  if(b>=a)return a;
  a=b;
 }
}
struct Case{
 int id,s,t,n,sq=-1,e[K]{},order[K]{};
 U M,b[K]{},ans=0,cnt=0;
 vector<U> pw[K];
 void prepare(){
  n=s+t;if(s<1||t<1||n>K||!M||M>INT64_MAX)throw runtime_error("range");
  int j=0;
  for(int i=0;i<n;i++){
   if(!(cin>>e[i])||e[i]<2||e[i]>64)throw runtime_error("exponent");
   if(e[i]==2){if(sq!=-1)throw runtime_error("two squares");sq=i;continue;}
   for(U a=1;;a++){
    U z=1;int q=0;
    while(q<e[i] && z<=M/a){z*=a;q++;}
    if(q!=e[i])break;
    pw[i].push_back(z);
   }
   order[j++]=i;
  }
  if(sq==-1)throw runtime_error("missing square");
  sort(order,order+n-1,[&](int a,int b){return pw[a].size()<pw[b].size();});
 }
 void validate(U a){
  b[sq]=a;U g=0,L=0,R=0,v[K]{};
  for(int i=0;i<n;i++){
   g=gcd(g,b[i]);v[i]=i==sq?a*a:pw[i][b[i]-1];
   (i<s?L:R)+=v[i];
  }
  if(g!=1)return;
  if(!L||L!=R||L>M)throw runtime_error("sum mismatch");
  for(int mask=1;mask+1<(1<<n);mask++){
   U x=0,y=0;
   for(int i=0;i<n;i++)if(mask>>i&1)(i<s?x:y)+=v[i];
   if(x==y)return;
  }
  cout<<"H "<<id<<' '<<L;
  for(int i=0;i<n;i++)cout<<' '<<b[i];
  cout<<'\n';ans++;
 }
 template<bool same>
 void last(int i,U lhs,U rhs){
  const auto& v=pw[i];
  const U hi=same?(rhs>lhs?rhs-lhs-1:0):M-rhs;
  const U lo=same?1:(lhs>=rhs?lhs-rhs+1:1);
  if(lo>hi)return;
  auto begin=lower_bound(v.begin(),v.end(),lo),end=upper_bound(begin,v.end(),hi);
  cnt+=U(end-begin);
  for(auto j=begin;j!=end;j++){
   U z=same?(rhs-lhs-*j):(rhs+*j-lhs);
   if(!smallQR[z%F]||!otherQR[z%G])continue;
   U a=isqrt_exact(z);
   if(a*a!=z)continue;
   b[i]=U(j-v.begin())+1;validate(a);
  }
 }
 // lhs is the partial sum on the square side, without the square.
 void run(int j,U lhs,U rhs){
  int i=order[j];bool same=(i<s)==(sq<s);
  if(j==n-2){
   if(same)last<true>(i,lhs,rhs);else last<false>(i,lhs,rhs);
   return;
  }
  U cap=M-(same?lhs:rhs);
  auto& v=pw[i];
  for(size_t a=0;a<v.size()&&v[a]<=cap;a++){
   b[i]=a+1;
   if(same)run(j+1,lhs+v[a],rhs);else run(j+1,lhs,rhs+v[a]);
  }
 }
};
} // square

namespace slabs {
// Disjoint-interval verification of signed power sums. C++17.
// All matching partial combinations are retained, even for repeated keys.
using I=int64_t;
using U=uint64_t;
constexpr int K=9;
#ifndef MAX_TABLE
#define MAX_TABLE 3000000
#endif
struct Entry{I key;uint32_t code;int next;};
struct Block{
 int len=0,pos[K]{};bool positive[K]{};
 U size=1;
 I low=0,high=0;
};
struct Test{
 int id,s,t,n,e[K]{},b[K]{},root[K]{};
 I M;
 U answers=0,nbuild=0,nscan=0;
 vector<I> pw[K];
 Block a,c;
 vector<Entry> table;
 vector<int> head;
 size_t limit,mask;
 void prepare(){
  n=s+t;
  if(s<=0||t<=0||n>K||M<=0||M>INT64_MAX/(2*n+1))throw runtime_error("outside signed verifier bounds");
  for(int i=0;i<n;i++){
   if(!(cin>>e[i])||e[i]<2||e[i]>64)throw runtime_error("exponent");
   for(I z=1;;z++){
    I p=1;int j=0;
    while(j<e[i]&&p<=M/z){p*=z;j++;}
    if(j<e[i])break;
    if(z>3000000)throw runtime_error("column too large");
    pw[i].push_back(p);
   }
   root[i]=int(pw[i].size());
  }
  long double best=1e90L;int pick=0;
  for(int f=1;f+1<(1<<n);f++){
   U l=1,r=1;int h1=0,h2=0;
   for(int i=0;i<n;i++){
    auto& z=(f>>i&1)?l:r;
    z=min<U>(z*root[i],5000000000ULL);
    auto& h=(f>>i&1)?h1:h2;h=max(h,root[i]);
   }
   if(l>UINT32_MAX||r>=5000000000ULL)continue;
   long double regions=1.L+1.5L*l/MAX_TABLE;
   long double cost=2.2L*l+r+regions*10.L*(l/h1+r/h2);
   if(cost<best){best=cost;pick=f;}
  }
  if(!pick)throw runtime_error("partition");
  auto plan=[&](Block& d,bool build){
   for(int i=0;i<n;i++)if(bool(pick>>i&1)==build){
    d.pos[d.len++]=i;d.size*=root[i];
    d.positive[i]=((i<s)==build);
    d.low+=d.positive[i]?1:-pw[i].back();
    d.high+=d.positive[i]?pw[i].back():-1;
   }
   sort(d.pos,d.pos+d.len,[&](int i,int j){return root[i]<root[j];});
  };
  plan(a,true);plan(c,false);
  limit=min<U>(a.size,MAX_TABLE);
  size_t h=1;while(h<limit*2)h*=2;
  mask=h-1;head.resize(h,-1);table.resize(limit);
 }
 size_t hash(I x)const{
  U z=U(x);z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;
  return (z^(z>>27))&mask;
 }
 void verify(uint32_t code){
  for(int h=a.len-1;h>=0;h--){int j=a.pos[h];b[j]=int(code%root[j])+1;code/=root[j];}
  I L=0,R=0,v[K]{};int g=0;
  for(int i=0;i<n;i++){
   g=gcd(g,b[i]);v[i]=pw[i][b[i]-1];
   if(i<s)L+=v[i];else{R+=v[i];v[i]=-v[i];}
  }
  if(code||L!=R)throw runtime_error("bad matching pair");
  if(g!=1||L>M)return;
  for(int set=1;set+1<(1<<n);set++){
   I z=0;
   for(int i=0;i<n;i++)if(set>>i&1)z+=v[i];
   if(z==0)return;
  }
  cout<<"H "<<id<<' '<<L;
  for(int i=0;i<n;i++)cout<<' '<<b[i];
  cout<<'\n';answers++;
 }
 size_t built=0;U scanned=0;
 template<bool build>
 bool walk(const Block& d,int step,I val,U code,I lo,I hi){
  const int j=d.pos[step];
  const bool pos=d.positive[j];
  const auto& v=pw[j];
  if(step+1<d.len){
   for(int z=0;z<root[j];z++){
    if(!build)b[j]=z+1;
    if(!walk<build>(d,step+1,pos?val+v[z]:val-v[z],build?code*root[j]+z:0,lo,hi))return false;
   }
   return true;
  }
  const I bot=pos?lo-val:val-hi,top=pos?hi-val:val-lo;
  if(top<1||bot>v.back())return true;
  auto f=bot<=1?v.begin():lower_bound(v.begin(),v.end(),bot);
  auto g=top>=v.back()?v.end():upper_bound(f,v.end(),top);
  if(build){
   if(built+size_t(g-f)>limit)return false;
   U h=code*root[j]+U(f-v.begin());
   for(;f!=g;f++,h++){
    I x=pos?val+*f:val-*f;int& p=head[hash(x)];
    table[built]={x,uint32_t(h),p};p=int(built++);
   }
  }else{
   scanned+=U(g-f);
   for(;f!=g;f++){
    I x=pos?val+*f:val-*f;
    for(int h=head[hash(x)];h!=-1;h=table[h].next){
     if(table[h].key==x){b[j]=int(f-v.begin())+1;verify(table[h].code);}
    }
   }
  }
  return true;
 }
 void region(I lo,I hi){
  fill(head.begin(),head.end(),-1);built=0;scanned=0;
  if(!walk<true>(a,0,0,0,lo,hi)){
   if(lo==hi)throw runtime_error("single key exceeds memory budget");
   I mid=lo+(hi-lo)/2;
   region(lo,mid);region(mid+1,hi);return;
  }
  // Count the whole complementary half, including values with no matching key.
  if(!walk<false>(c,0,0,0,lo,hi))throw runtime_error("scan");
  nbuild+=built;nscan+=scanned;
 }
 void run(){
  prepare();
  region(min(a.low,c.low),max(a.high,c.high));
  if(nbuild!=a.size||nscan!=c.size)throw runtime_error("incomplete region coverage");
  cout<<"D "<<id<<' '<<M<<' '<<answers<<' '<<nbuild<<' '<<nscan<<endl;
 }
};
} // slabs

namespace wide {
// Independent verifier for cases with one square. C++17. No search-engine code.
using U=__uint128_t;
constexpr U cap96=(U(1)<<96)-1;
static U read_bound(const string& digits) {
 U x=0;
 for(char c:digits){
  if(c<'0'||c>'9'||x>(cap96-U(c-'0'))/10)throw runtime_error("wide bound");
  x=x*10+U(c-'0');
 }
 if(!x)throw runtime_error("zero bound");
 return x;
}
static string dec(U u){
 string r;
 do{r+=char('0'+u%10);u/=10;}while(u);
 reverse(r.begin(),r.end());return r;
}
static constexpr int K=9,F=256*3*5*7,G=11*13*17*19;
using square::smallQR;
using square::otherQR;
static U isqrt_exact(U x){
 if(x<2)return x;
 int bits=0;
 for(U v=x;v>0;v>>=1)++bits;
 U a=U(1)<<((bits+1)/2);
 for(;;){
  U b=(a+x/a)/2;
  if(b>=a)return a;
  a=b;
 }
}
struct Case{
 int id,s,t,n,sq=-1,e[K]{},order[K]{};
 U M,b[K]{},ans=0,cnt=0;
 vector<U> pw[K];
 void prepare(){
  n=s+t;if(s<1||t<1||n>K||!M||M>cap96)throw runtime_error("range");
  int j=0;
  for(int i=0;i<n;i++){
   if(!(cin>>e[i])||e[i]<2||e[i]>64)throw runtime_error("exponent");
   if(e[i]==2){if(sq!=-1)throw runtime_error("two squares");sq=i;continue;}
   for(U a=1;;a++){
    U z=1;int q=0;
    while(q<e[i] && z<=M/a){z*=a;q++;}
    if(q!=e[i])break;
    pw[i].push_back(z);
   }
   order[j++]=i;
  }
  if(sq==-1)throw runtime_error("missing square");
  sort(order,order+n-1,[&](int a,int b){return pw[a].size()<pw[b].size();});
 }
 void validate(U a){
  b[sq]=a;U g=0,L=0,R=0,v[K]{};
  for(int i=0;i<n;i++){
   g=gcd(uint64_t(g),uint64_t(b[i]));v[i]=i==sq?a*a:pw[i][b[i]-1];
   (i<s?L:R)+=v[i];
  }
  if(g!=1)return;
  if(!L||L!=R||L>M)throw runtime_error("sum mismatch");
  for(int mask=1;mask+1<(1<<n);mask++){
   U x=0,y=0;
   for(int i=0;i<n;i++)if(mask>>i&1)(i<s?x:y)+=v[i];
   if(x==y)return;
  }
  cout<<"H "<<id<<' '<<dec(L);
  for(int i=0;i<n;i++)cout<<' '<<dec(b[i]);
  cout<<'\n';ans++;
 }
 template<bool same>
 void last(int i,U lhs,U rhs){
  const auto& v=pw[i];
  const U hi=same?(rhs>lhs?rhs-lhs-1:0):M-rhs;
  const U lo=same?1:(lhs>=rhs?lhs-rhs+1:1);
  if(lo>hi)return;
  auto begin=lower_bound(v.begin(),v.end(),lo),end=upper_bound(begin,v.end(),hi);
  cnt+=U(end-begin);
  for(auto j=begin;j!=end;j++){
   U z=same?(rhs-lhs-*j):(rhs+*j-lhs);
   if(!smallQR[size_t(z%F)]||!otherQR[size_t(z%G)])continue;
   U a=isqrt_exact(z);
   if(a*a!=z)continue;
   b[i]=U(j-v.begin())+1;validate(a);
  }
 }
 // lhs is the partial sum on the square side, without the square.
 void run(int j,U lhs,U rhs){
  int i=order[j];bool same=(i<s)==(sq<s);
  if(j==n-2){
   if(same)last<true>(i,lhs,rhs);else last<false>(i,lhs,rhs);
   return;
  }
  U cap=M-(same?lhs:rhs);
  auto& v=pw[i];
  for(size_t a=0;a<v.size()&&v[a]<=cap;a++){
   b[i]=a+1;
   if(same)run(j+1,lhs+v[a],rhs);else run(j+1,lhs,rhs+v[a]);
  }
 }
};
} // wide

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    using namespace square;
    for(U i=0;i<F;i++) smallQR[i*i%F]=1;
    for(U i=0;i<G;i++) otherQR[i*i%G]=1;
    char mode;
    int id=0,s,t;
    int64_t M;
    try {
        while(cin>>mode) {
            if(mode=='W'){
                string bound;
                if(!(cin>>id>>bound>>s>>t)||s<=0||s>9||t<=0||t>9||s+t>9)
                    throw runtime_error("invalid wide header");
                wide::Case z;
                z.id=id; z.M=wide::read_bound(bound); z.s=s; z.t=t;
                z.prepare(); z.run(0,0,0);
                cout<<"D "<<id<<' '<<wide::dec(z.M)<<' '<<wide::dec(z.ans)<<" 0 "<<wide::dec(z.cnt)<<'\n';
                cout.flush();
                if(!cout)throw runtime_error("write failure");
                continue;
            }
            if(!(cin>>id>>M>>s>>t)||M<=0||s<=0||t<=0||s>9||t>9||s+t>9)
                throw runtime_error("invalid header");
            if(mode=='R') {
                regular::Case z;
                z.id=id; z.M=M; z.s=s; z.t=t; z.run();
            } else if(mode=='Q') {
                square::Case z;
                z.id=id; z.M=M; z.s=s; z.t=t;
                z.prepare(); z.run(0,0,0);
                cout<<"D "<<id<<' '<<M<<' '<<z.ans<<" 0 "<<z.cnt<<'\n';
            } else if(mode=='B') {
                slabs::Test z;
                z.id=id; z.M=M; z.s=s; z.t=t; z.run();
            } else throw runtime_error("invalid method");
            cout.flush();
            if(!cout) throw runtime_error("write failure");
        }
        return cin.eof()?0:1;
    } catch(const exception& problem) {
        cerr<<"Case "<<id<<": "<<problem.what()<<'\n';
        return 2;
    }
}
