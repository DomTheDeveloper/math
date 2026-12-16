// Online simulation of limited space for pending rows. All rows have a fallback.
// The request at step i is triggered by the fundamental cycle at i.
// No lookup of first-use times or other future annotations is allowed here.
#include <array>
#include <algorithm>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
#include <stdexcept>
#include <queue>
using namespace std;using U=uint32_t;
constexpr U N=1494108,begin_test=800000,end_test=1390000,H=100000;
void check(bool b){if(!b)throw runtime_error("bad trace");}
int main(int argc,char**argv){
    if(argc!=3)return 1;
    vector<array<double,2>> mass(N);ifstream mm(argv[1],ios::binary);
    check(bool(mm.read((char*)mass.data(),N*16)));
    ifstream c(argv[2],ios::binary);vector<vector<U>> requests(N);vector<bool> closing(N);
    auto read=[&](){U v;check(bool(c.read((char*)&v,4)));return v;};
    while(c.peek()!=EOF){
        U n=read(),i=read();check(n&&i<N);closing[i]=true;
        for(U j=1;j<n;j++){U k=read();check(k<i);requests[i].push_back(k);}
    }
    cout<<"capacity,policy,requests,hits,misses,admissions,evictions,peak,hit_pct\n";
    for(U cap:{1000,5000,10000,20000,50000,100000}){
        for(int policy=0;policy<2;policy++){
            // Equal weights evict the oldest row first.
            using P=pair<double,U>;priority_queue<P,vector<P>,greater<P>> q;
            vector<bool> hot(N),served(N);
            U resident=0,admit=0,evict=0,peak=0,count=0,hits=0;
            auto remove=[&](U id){if(hot[id]){hot[id]=false;--resident;}};
            for(U i=begin_test;i<end_test+H;++i){
                if(i>begin_test+H)remove(i-H-1);
                if(closing[i]){
                    for(U k:requests[i]){
                        if(k<begin_test||served[k])continue;
                        if(k<end_test&&i-k<=H){++count;hits+=hot[k];}
                        served[k]=true;remove(k);
                    }
                }else{
                    auto [l,r]=mass[i];double v=policy?expm1(-l/32.)*expm1(-r/32.):1.;
                    while(!q.empty()&&!hot[q.top().second])q.pop();
                    if(resident==cap){
                        if(q.top().first>v)continue;
                        remove(q.top().second);q.pop();++evict;
                    }
                    q.push({v,i});hot[i]=true;admit++;resident++;peak=max(peak,resident);
                    // Bound the size of the lazy priority queue.
                    if(q.size()>size_t(3)*cap){
                        decltype(q) clean;
                        while(!q.empty()){if(hot[q.top().second])clean.push(q.top());q.pop();}
                        q.swap(clean);
                    }
                }
            }
            check(count==9018&&peak<=cap);
            cout<<cap<<','<<(policy?"component":"fifo")<<','<<count<<','<<hits<<','<<count-hits<<','<<admit<<','<<evict<<','<<peak<<','<<100.*hits/count<<'\n';
        }
    }
}
