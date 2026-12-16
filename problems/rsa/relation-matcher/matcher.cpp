// Standalone analysis of a recorded two-label multigraph. No factorization routines.
// The input is a stream of little-endian u32 triples (work, cumulative cycles,
// number of new edges) followed by that many (u32,u32) pairs per block.
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <fstream>
#include <iostream>
#include <memory>
#include <numeric>
#include <random>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>
#include <zlib.h>
using namespace std;
using U=uint32_t; using I=int32_t;
struct Edge {U a,b;};
struct Batch {U work,cycles,end;};
struct Stream {vector<Batch> b;vector<Edge> e;};
static void require(bool ok,const char* msg){if(!ok)throw runtime_error(msg);}
Stream load(const string &path){
    Stream s; gzFile f=gzopen(path.c_str(),"rb");require(f,"input missing");
    for(;;){
        U b[3];int n=gzread(f,b,sizeof(b)); if(!n)break;
        require(n==sizeof(b)&&b[2]<1000000&&s.e.size()+b[2]<100000000,"invalid block");
        auto p=s.e.size();s.e.resize(p+b[2]);
        require(gzread(f,s.e.data()+p,b[2]*8)==int(b[2]*8),"incomplete block");
        s.b.push_back({b[0],b[1],U(s.e.size())});
    }
    require(gzclose(f)==Z_OK&&!s.b.empty()&&!s.e.empty(),"empty/corrupt input");
    for(auto e:s.e)require(e.a&&e.b,"zero is reserved");
    return s;
}
struct Forest {
    vector<I> p;
    Forest(U n){p.reserve(n);}
    U make(){p.push_back(-1);return p.size()-1;}
    U root(U i){while(p[i]>=0){U j=p[i];if(p[j]>=0)p[i]=p[j];i=j;}return i;}
    bool match(U i,U j){
        i=root(i);j=root(j);if(i==j)return true;
        if(p[i]>p[j])swap(i,j);
        p[i]+=p[j];p[j]=i;return false;
    }
};
struct Output{vector<U> hits;vector<U> counts;};
Output reference(const Stream&s){
    unordered_map<U,U> map;map.reserve(2*s.e.size()+1);
    Forest f(2*s.e.size()+1);Output out;
    auto key=[&](U x){auto it=map.try_emplace(x,map.size());if(it.second)f.make();return it.first->second;};
    U i=0;
    for(auto b:s.b){
        for(;i<b.end;i++){auto [x,y]=s.e[i];U a=key(x),c=key(y);
            if(f.match(a,c))out.hits.push_back(i);}
        out.counts.push_back(out.hits.size());
    }
    return out;
}
// A slot stores a label and a signed parent. Parent < 0 encodes negative size.
// Zero is a valid slot. Empty slots are identified solely by the zero label.
struct Slots{
    struct S{U tag;I parent;};
    size_t cap;U mask;unique_ptr<S[]> t;
    explicit Slots(U n):cap(4){while(cap*3/4<size_t(n)*2+1)cap*=2;
        mask=cap-1;t.reset(new S[cap]());}
    inline U hash(U x)const{return U((uint64_t(x)*11400714819323198485ull)>>32)&mask;}
    inline U key(U x){U p=hash(x);while(t[p].tag&&t[p].tag!=x)p=(p+1)&mask;
        if(!t[p].tag)t[p]={x,-1};return p;}
    inline U root(U a){while(t[a].parent>=0){
        U b=t[a].parent; if(t[b].parent>=0)t[a].parent=t[b].parent;a=b;}return a;}
    inline bool match(U x,U y){
        if(x==y)return true;
        U a=key(x),b=key(y);
        a=root(a);b=root(b);
        if(a==b)return true;
        if(t[a].parent>t[b].parent)swap(a,b);
        t[a].parent+=t[b].parent;t[b].parent=a;return false;
    }
};
// Prefetch reads addresses inside the current batch only. The decision for
// edge i uses the prefix ending at i. New labels are always compared in full.
template<int look> Output compact(const Stream&s){
    Slots f(s.e.size());Output out;
    U i=0;
    for(auto b:s.b){
        for(;i<b.end;i++){
            if constexpr(look>0)if(i+look<b.end){
                auto [a,c]=s.e[i+look];__builtin_prefetch(&f.t[f.hash(a)],1,1);
                __builtin_prefetch(&f.t[f.hash(c)],1,1);
            }
            auto [x,y]=s.e[i];if(f.match(x,y))out.hits.push_back(i);
        }
        out.counts.push_back(out.hits.size());
    }
    return out;
}
void check(const Stream&s,const Output&o,const Output&gold){
    require(o.counts==gold.counts&&o.hits==gold.hits,"mismatched event IDs");
    for(U i=0;i<s.b.size();i++)require(o.counts[i]==s.b[i].cycles,"recorded count mismatch");
}
double cpu(){timespec t;clock_gettime(CLOCK_PROCESS_CPUTIME_ID,&t);return t.tv_sec+1.e-9*t.tv_nsec;}
void bench(const Stream&s,const Output& gold,int repeats){
    vector<string> names={"reserved_map","packed","packed_prefetch"};
    mt19937 rng(3317);array<int,3> order={0,1,2};
    cout<<"round,method,cpu_ms,wall_ms,matches\n";
    for(int k=0;k<=repeats;++k){
        shuffle(order.begin(),order.end(),rng);
        for(int mode:order){
            auto a=chrono::steady_clock::now();double t0=cpu();
            Output o=mode==0?reference(s):mode==1?compact<0>(s):compact<24>(s);
            double dt=cpu()-t0;auto b=chrono::steady_clock::now();
            check(s,o,gold);
            if(k)cout<<k<<','<<names[mode]<<','<<dt*1000<<','<<chrono::duration<double,milli>(b-a).count()<<','<<o.hits.size()<<endl;
        }
    }
}
struct Arc{U v,id;};
struct Tree{
    vector<U> offset,parent,depth,edge;
    vector<Arc> arcs;
    Tree(const vector<Edge>&es,const vector<unsigned char>&hit,U n):offset(n+1),parent(n,UINT32_MAX),depth(n),edge(n,UINT32_MAX){
        for(U i=0;i<es.size();i++)if(!hit[i]){offset[es[i].a+1]++;offset[es[i].b+1]++;}
        partial_sum(offset.begin(),offset.end(),offset.begin());arcs.resize(offset[n]);auto next=offset;
        for(U i=0;i<es.size();i++)if(!hit[i]){auto [x,y]=es[i];arcs[next[x]++]={y,i};arcs[next[y]++]={x,i};}
        vector<U> queue;queue.reserve(n);
        for(U start=0;start<n;start++)if(parent[start]==UINT32_MAX){
            parent[start]=start;queue.clear();queue.push_back(start);
            for(U j=0;j<queue.size();j++){U v=queue[j];
                for(U k=offset[v];k<offset[v+1];++k){auto [u,id]=arcs[k];if(parent[u]!=UINT32_MAX)continue;
                    parent[u]=v;edge[u]=id;depth[u]=depth[v]+1;queue.push_back(u);}
            }
        }
    }
    template<class F>void path(U x,U y,F visit)const{
        while(x!=y){if(depth[x]<depth[y])swap(x,y);
            require(depth[x]>0,"invalid path");visit(edge[x]);x=parent[x];}
    }
};
void extract(const Stream&s,const Output&gold,const string&dir){
    const U m=s.e.size();vector<unsigned char> hit(m),type(m);
    for(U i:gold.hits)hit[i]=1;
    vector<U> first(m,UINT32_MAX),uses(m),degree;vector<Edge> compacted;compacted.reserve(m);
    unordered_map<U,U> ids;ids.reserve(2*m+1);Forest F(2*m+1);
    auto key=[&](U x){auto it=ids.try_emplace(x,ids.size());if(it.second){F.make();degree.push_back(0);}return it.first->second;};
    key(1);
    ofstream features(dir+"/events.bin",ios::binary);require(bool(features),"cannot write events");
    for(U i=0;i<m;++i){
        auto [x,y]=s.e[i];U a=key(x),b=key(y);compacted.push_back({a,b});
        U r=F.root(a),t=F.root(b),hub=F.root(0);
        U du=degree[a],dv=degree[b];
        U su=-F.p[r],sv=-F.p[t];
        U v[8]={x,y,du,dv,su,sv,U(r==hub),U(t==hub)};
        features.write((char*)v,sizeof(v));
        require(F.match(a,b)==bool(hit[i]),"independent prefix mismatch");
        ++degree[a];++degree[b];
    }
    features.close();
    Tree tree(compacted,hit,ids.size());
    ofstream cert(dir+"/cycles.bin",ios::binary);
    ofstream classes(dir+"/roles.bin",ios::binary);
    require(bool(cert)&&bool(classes),"cannot create outputs");
    vector<U> path;
    for(U i:gold.hits){
        auto [a,b]=compacted[i];path.clear();path.push_back(i);
        tree.path(a,b,[&](U k){require(k<i&&!hit[k],"noncausal path");path.push_back(k);});
        U n=path.size();cert.write((char*)&n,4);cert.write((char*)path.data(),4*n);
        for(U k:path){first[k]=min(first[k],i);++uses[k];}
    }
    for(U i=0;i<m;++i){U rec[3]={hit[i],first[i],uses[i]};classes.write((char*)rec,sizeof(rec));}
    require(cert.good()&&classes.good(),"write error");
    cerr<<"Edges "<<m<<", vertices "<<ids.size()<<", witnesses "<<gold.hits.size()<<"\n";
}
int main(int argc,char**argv){
    try{
        require(argc>=3,"usage: matcher EDGES.gz bench [rounds] | extract DIRECTORY");
        auto s=load(argv[1]);auto gold=compact<24>(s);check(s,gold,gold);
        if(string(argv[2])=="bench")bench(s,gold,argc>3?stoi(argv[3]):11);
        else {require(argc==4&&string(argv[2])=="extract","invalid command");extract(s,gold,argv[3]);}
    }catch(const exception&ex){cerr<<ex.what()<<'\n';return 1;}
    return 0;
}
