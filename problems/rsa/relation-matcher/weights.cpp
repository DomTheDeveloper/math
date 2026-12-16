// Measure component masses before each insertion. Each union adds the
// two masses. The special vertex 1 is treated as saturated.
#include <vector>
#include <fstream>
#include <unordered_map>
#include <cstdint>
#include <numeric>
#include <iostream>
#include <algorithm>
using namespace std;
using U=uint32_t;
int main(int argc,char**argv){
 if(argc!=3)return 1;
 ifstream input(argv[1],ios::binary);ofstream output(argv[2],ios::binary);
 unordered_map<U,U> id;id.reserve(2000000);
 vector<U> p,size;
 vector<double> weight;
 auto get=[&](U x){
    auto it=id.try_emplace(x,id.size());
    if(it.second){p.push_back(it.first->second);size.push_back(1);weight.push_back(2097152.0/x);}
    U a=it.first->second;
    while(p[a]!=a)a=p[a]=p[p[a]];
    return a;
 };
 U buf[8],n=0;
 while(input.read((char*)buf,sizeof(buf))){
    U a=get(buf[0]),b=get(buf[1]);
    if(size[a]!=buf[4]||size[b]!=buf[5])return 2;
    double pair[2]={weight[a],weight[b]};
    output.write((const char*)pair,sizeof(pair));
    if(a!=b){
        if(size[a]<size[b])swap(a,b);
        p[b]=a;size[a]+=size[b];weight[a]+=weight[b];
    }
    ++n;
 }
 return n==1494108&&output.good()?0:3;
}
