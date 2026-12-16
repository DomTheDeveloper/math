// Includes reading and decompressing the gzip archive, allocating, matching,
// checking the full answer vector, and releasing the graph and output.
// OS file cache warm. Input bits are identical across all variants.
#define main run_matcher
#include "matcher.cpp"
#undef main
int main(int argc,char **argv){
    if(argc<2)return 1;
    const string file=argv[1];auto gold=compact<24>(load(file));
    mt19937 rng(6342);array<int,3> order={0,1,2};vector<string> names={"reserved_map","packed","packed_prefetch"};
    cout<<"round,method,cpu_ms,wall_ms,matches\n";
    int rounds=argc>=3?stoi(argv[2]):9;
    for(int k=0;k<=rounds;++k){
        shuffle(order.begin(),order.end(),rng);
        for(int mode:order){
            auto a=chrono::steady_clock::now();double t=cpu();
            {
                auto s=load(file);
                auto o=mode==0?reference(s):mode==1?compact<0>(s):compact<24>(s);
                check(s,o,gold);
            }
            double dt=cpu()-t;auto b=chrono::steady_clock::now();
            if(k)cout<<k<<','<<names[mode]<<','<<dt*1000<<','<<chrono::duration<double,milli>(b-a).count()<<','<<gold.hits.size()<<endl;
        }
    }
}
