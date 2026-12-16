// Timed, fixed-capacity cache routing for the held-out stream. Inputs are
// precomputed *prefix* masses and cycle membership requests at their arrival.
// A cache miss is counted. No external I/O or payload is simulated.
#include <array>
#include <algorithm>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <deque>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <stdexcept>
#include <vector>
using namespace std;
using U=uint32_t;
constexpr U N=1494108,START=800000,STOP=1390000,H=100000,CAP=10000;
void check(bool b){if(!b)throw runtime_error("trace or count error");}
struct Query{U id,offset,count;};
struct Trace{vector<array<double,2>> w;vector<Query> req;vector<U> rows;};
struct Counts {U admitted=0,total=0,hits=0,peak=0;};
template<int mode> Counts run(const Trace&t,double threshold){
    vector<unsigned char> hot(N),served(N);
    Counts s;U live=0;deque<U> fifo;
    auto forget=[&](U i){if(hot[i]){hot[i]=0;live--;}};
    U z=0;
    for(U i=START;i<STOP+H;i++){
        if(i>START+H)forget(i-H-1);
        if(z<t.req.size()&&i==t.req[z].id){
            auto r=t.req[z++];
            for(U k=r.offset;k<r.offset+r.count;k++){
                U j=t.rows[k];if(j<START||served[j])continue;
                if(j<STOP&&i-j<=H){s.total++;s.hits+=hot[j];}
                served[j]=1;forget(j);
            }
        }else{
            if constexpr(mode==1){
                auto [x,y]=t.w[i];
                if(expm1(-x/32.)*expm1(-y/32.)<threshold)continue;
            }
            if constexpr(mode==2){
                auto [x,y]=t.w[i];
                if(x*y<threshold*(x+32.)*(y+32.))continue;
            }
            while(!fifo.empty()&&!hot[fifo.front()])fifo.pop_front();
            if(live==CAP){forget(fifo.front());fifo.pop_front();}
            s.admitted++;hot[i]=1;fifo.push_back(i);live++;s.peak=max(s.peak,live);
        }
    }
    check(s.total==9018&&s.peak<=CAP);
    if constexpr(mode==0)check(s.hits==919);
    return s;
}
int main(int argc,char**argv){
    if(argc!=3)return 1;Trace t;
    t.w.resize(N);ifstream mm(argv[1],ios::binary);check(bool(mm.read((char*)t.w.data(),N*16)));
    ifstream c(argv[2],ios::binary);auto read=[&](){U v;check(bool(c.read((char*)&v,4)));return v;};
    vector<bool> closing(N);
    while(c.peek()!=EOF){
        U n=read(),i=read();check(n&&i<N);closing[i]=true;
        if(i>=START)t.req.push_back({i,U(t.rows.size()),n-1});
        for(U j=1;j<n;j++){U k=read();check(k<i);if(i>=START)t.rows.push_back(k);}
    }
    // Pick the 95th percentile of pending training rows, separately per score.
    vector<double> a,b;
    for(U i=0;i<START-H;i++)if(!closing[i]){
        auto [x,y]=t.w[i];a.push_back(expm1(-x/32.)*expm1(-y/32.));b.push_back(x*y/((32.+x)*(32.+y)));
    }
    sort(a.begin(),a.end());sort(b.begin(),b.end());U q=ceil((a.size()-1)*.95);
    double ta=a[q],tb=b[q];cerr<<"thresholds "<<ta<<' '<<tb<<'\n';
    mt19937 rng(131);array<U,3> order={0,1,2};
    cout<<"round,method,wall_ms,requests,hits,misses,admissions,peak\n";
    for(U j=0;j<=17;j++){
        shuffle(order.begin(),order.end(),rng);
        for(U kind:order){
            auto start=chrono::steady_clock::now();
            auto s=kind==0?run<0>(t,0.):kind==1?run<1>(t,ta):run<2>(t,tb);
            double ms=chrono::duration<double,milli>(chrono::steady_clock::now()-start).count();
            if(j)cout<<j<<','<<(kind==0?"fifo":kind==1?"exponential":"rational")<<','<<ms<<','<<s.total<<','<<s.hits<<','<<s.total-s.hits<<','<<s.admitted<<','<<s.peak<<'\n';
        }
    }
}
