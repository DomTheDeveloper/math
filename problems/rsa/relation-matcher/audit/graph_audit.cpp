// Independent audit of a fixed, already recorded undirected multigraph.
// Build on little-endian Linux with g++ -std=c++17 -O3 graph_audit.cpp -lz -o audit
// Run ./audit Edges.gz in an empty output directory.
#ifdef NDEBUG
#undef NDEBUG
#endif
#include <bits/stdc++.h>
#include <zlib.h>
using namespace std;
using U=uint32_t;
struct Dsu{
    vector<int> a;
    Dsu(int n):a(n,-1){}
    int root(int x) {int v=x;while(a[v]>=0)v=a[v];while(x!=v){int y=a[x];a[x]=v;x=y;}return v;}
    bool merge(int x,int y){x=root(x);y=root(y);if(x==y)return false;if(a[x]>a[y])swap(x,y);a[x]+=a[y];a[y]=x;return true;}
};
struct Edge{int a,b;};
struct Batch {int upto,poly,nullity;};
int main(int argc,char**argv) {
    if(argc!=2) return 1;
    gzFile f=gzopen(argv[1],"rb");assert(f);
    vector<Edge> E; vector<Batch>B;vector<int> labels;
    U h[3];int got;
    while((got=gzread(f,h,12))==12){
        for(U j=0;j<h[2];++j){
            U ab[2];assert(gzread(f,ab,8)==8 && ab[0]<=INT_MAX && ab[1]<=INT_MAX);
            labels.push_back(ab[0]);labels.push_back(ab[1]);
            E.push_back({(int)ab[0],(int)ab[1]});
        }
        B.push_back({(int)E.size(),(int)h[0],(int)h[1]});
    }
    assert(got==0 && gzclose(f)==Z_OK);
    sort(labels.begin(),labels.end());labels.erase(unique(labels.begin(),labels.end()),labels.end());
    int n=labels.size(),m=E.size();
    auto id=[&](int v){return int(lower_bound(labels.begin(),labels.end(),v)-labels.begin());};
    vector<int> seq(m);iota(seq.begin(),seq.end(),0);
    vector<int> degree(n); vector<unsigned char> repeat(m),type(m),newCount(m),close(m);
    for(auto&e:E){
        if(e.a>e.b)swap(e.a,e.b);
        e.a=id(e.a);e.b=id(e.b);
        ++degree[e.a];++degree[e.b];
    }
    sort(seq.begin(),seq.end(),[&](int a,int b){return tie(E[a].a,E[a].b,a)<tie(E[b].a,E[b].b,b);});
    // Table by endpoint multiplicity.
    map<int,int> counts[3];
    for(int i=0,j;i<m;i=j){
        Edge e=E[seq[i]];
        int t=e.a==e.b?0:(labels[e.a]==1?1:2);
        for(j=i;j<m&&E[seq[j]].a==e.a&&E[seq[j]].b==e.b;j++){
            int r=seq[j];repeat[r]=j>i;type[r]=t;
        }
        counts[t][j-i]++;
    }
    ofstream mult("multiplicities.csv");
    mult<<"type,multiplicity,unique_pairs,number_of_edges\n";
    const char* types[]={"loop","single","double"};
    for(int t=0;t<3;++t){
        int a=0,b=0,r=0,d=0;
        for(auto[k,c]:counts[t]){
            a+=c;b+=k*c;if(k>1){r+=c;d+=k*c;}
            mult<<types[t]<<','<<k<<','<<c<<','<<k*c<<'\n';
        }
        cout<<types[t]<<" distinct="<<a<<" edges="<<b<<" repeated_pairs="<<r<<" edges_in_repeated_pairs="<<d<<" excess="<<b-a<<" max_mult="<<counts[t].rbegin()->first<<"\n";
    }
    vector<int> off(n+1),cursor(n);
    partial_sum(degree.begin(),degree.end(),off.begin()+1);
    vector<int> inc(2*m);
    Dsu forest(n);int rank=0,batch=0;int first2=-1;
    vector<int> seen(n);
    int nloops=0, npairs=0, longer=0;
    for(int i=0;i<m;++i){
        auto [a,b]=E[i];
        newCount[i]=!seen[a]+(a!=b&&!seen[b]);
        seen[a]++;seen[b]++;
        inc[off[a]+cursor[a]++]=i;inc[off[b]+cursor[b]++]=i;
        close[i]=!forest.merge(a,b);
        rank+=close[i];
        if(close[i]){if(a==b)nloops++;else if(repeat[i])npairs++;else longer++;}
        if(rank==75775&&first2<0)first2=i+1;
        while(batch<(int)B.size()&&B[batch].upto==i+1){assert(B[batch].nullity==rank);++batch;}
    }
    assert(batch==(int)B.size());
    int components=count_if(forest.a.begin(),forest.a.end(),[](int a){return a<0;});
    cout<<"checked="<<batch<<" vertices="<<n<<" edges="<<m<<" components="<<components<<" rank="<<rank<<" target75775_at="<<first2<<"\n";
    cout<<"online_loops="<<nloops<<" online_parallel_nonloops="<<npairs<<" online_longer="<<longer<<"\n";
    // Exact 2-core via iterative leaf peeling, counting a loop as two incidences.
    vector<unsigned char> removed(m),bridge(m);
    vector<int> stack;
    for(int v=0;v<n;++v)if(degree[v]==1)stack.push_back(v);
    while(!stack.empty()){
        int u=stack.back();stack.pop_back();if(!degree[u])continue;
        assert(degree[u]==1);
        for(int k=off[u];k<off[u+1];k++){
            int e=inc[k];if(removed[e])continue;
            int v=E[e].a^E[e].b^u;
            removed[e]=1;degree[u]--;if(--degree[v]==1)stack.push_back(v);
            break;
        }
    }
    int peeled=count(removed.begin(),removed.end(),1);
    int corevertices=count_if(degree.begin(),degree.end(),[](int i){return i>=2;});
    // Iterative Tarjan. Exclude only the actual parent edge, even when the endpoints recur.
    vector<int> tin(n),low(n),par(n,-1);int t=0;
    for(int start=0;start<n;++start){
        if(tin[start])continue;
        tin[start]=low[start]=++t;stack.push_back(start);
        while(!stack.empty()){
            int u=stack.back();
            if(cursor[u]){
                int e=inc[off[u]+--cursor[u]];if(e==par[u])continue;
                int v=E[e].a^E[e].b^u;
                if(tin[v])low[u]=min(low[u],tin[v]);
                else{par[v]=e;tin[v]=low[v]=++t;stack.push_back(v);}
            }else{
                stack.pop_back();int e=par[u];if(e<0)continue;
                int v=E[e].a^E[e].b^u;
                if(low[u]>tin[v])bridge[e]=1;
                low[v]=min(low[u],low[v]);
            }
        }
    }
    int bridges=count(bridge.begin(),bridge.end(),1);
    cout<<"peeled="<<peeled<<" core_edges="<<m-peeled<<" core_vertices="<<corevertices<<" bridges="<<bridges<<" core_bridges="<<bridges-peeled<<" supported="<<m-bridges<<" forest_supported="<<m-bridges-rank<<"\n";
    // Independent validation by covering the arrival-order spanning forest with fundamental cycles.
    // Every first-time path marks the earliest prefix in which those tree edges lie on any cycle.
    vector<int> parent(n,-1),depth(n),first(m,-1),skip(n);iota(skip.begin(),skip.end(),0);
    for(int s=0;s<n;s++){
        if(parent[s]!=-1)continue;
        parent[s]=s;stack.push_back(s);
        while(!stack.empty()){
            int u=stack.back();stack.pop_back();
            for(int k=off[u];k<off[u+1];k++){
                int e=inc[k];if(close[e])continue;
                int v=E[e].a^E[e].b^u;if(parent[v]!=-1)continue;
                parent[v]=u;par[v]=e;depth[v]=depth[u]+1;stack.push_back(v);
            }
        }
    }
    auto nextUncovered=[&](int v){while(v!=skip[v]){skip[v]=skip[skip[v]];v=skip[v];}return v;};
    int supp=0;
    for(int i=0;i<m;i++){
        if(!close[i])continue;
        first[i]=i;supp++;
        int u=nextUncovered(E[i].a),v=nextUncovered(E[i].b);
        while(u!=v){
            if(depth[u]<depth[v])swap(u,v);
            int e=par[u];assert(e>=0 && e<i && !close[e] && first[e]==-1);
            first[e]=i;supp++;u=skip[u]=nextUncovered(parent[u]);
        }
        if(i+1==first2)cout<<"supported_at_target="<<supp<<"\n";
    }
    vector<int> lag;
    int statistics[3][3][5]={};
    for(int i=0;i<m;i++){
        assert(bridge[i]==(first[i]==-1));assert(!removed[i]||bridge[i]);assert(!close[i]||!bridge[i]);
        if(!bridge[i]&&!close[i])lag.push_back(first[i]-i);
        int*t=statistics[type[i]][newCount[i]];
        t[0]++;t[1]+=close[i];t[2]+=first[i]>i;t[3]+=bridge[i];t[4]+=removed[i];
    }
    sort(lag.begin(),lag.end());
    cout<<"first-cycle delay of supported forest edges in arriving edges (nearest rank)\n";
    for(int p:{10,25,50,75,90,95,99,100})cout<<p<<"%="<<lag[(lag.size()*p+99)/100-1]<<" ";
    cout<<"\n";
    ofstream stat("support.csv");stat<<"type,new_vertices,edges,immediate_closure,later_supported,bridges,peeled\n";
    for(int t=0;t<3;t++)for(int r=0;r<3;r++){auto&a=statistics[t][r];if(!a[0])continue;
        stat<<types[t]<<','<<r;for(int x:a)stat<<','<<x;stat<<'\n';}
    ofstream delays("delays.csv");delays<<"max_edges_elapsed,forest_edges_supported_by_then,forest_edges_still_needed_later\n";
    for(int d:{100,1000,10000,25000,50000,100000,200000,250000,500000,750000,1000000,1250000,1500000}){
        auto i=upper_bound(lag.begin(),lag.end(),d);delays<<d<<','<<i-lag.begin()<<','<<lag.end()-i<<'\n';
    }
    // Post hoc only. Labels use the original, full graph prefix.
    ofstream losses("losses.csv"); losses<<"rule_using_full_stream,retained,rank,lost_rank\n";
    auto replay=[&](const char* policy,auto keep){
        Dsu d(n);int retained=0,cycles=0;
        for(int i=0;i<m;++i)if(keep(i)){
            retained++;cycles+=!d.merge(E[i].a,E[i].b);
        }
        losses<<policy<<','<<retained<<','<<cycles<<','<<rank-cycles<<'\n';
    };
    replay("All nonbridges",[&](int i){return !bridge[i];});
    replay("Only immediate closures",[&](int i){return close[i];});
    replay("Both labels previously seen",[&](int i){return newCount[i]==0;});
    replay("At least one label previously seen",[&](int i){return newCount[i]<=1;});
    replay("Never drop the first link to label 1 or edges with both labels known",[&](int i){return type[i]!=2||newCount[i]==0;});
    replay("Loops and single-label edges",[&](int i){return type[i]!=2;});
    for(int age:{10000,100000,500000,1000000,1490805}){
        replay(("First covered within "+to_string(age)+" edges").c_str(),[&](int i){
            return first[i]>=i&&first[i]-i<=age;});
    }
}
