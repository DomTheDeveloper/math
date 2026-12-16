// Verify every fundamental cycle independently by toggling all endpoints.
// Count occupied parity coordinates of the full projected cycle vectors.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <fstream>
#include <stdexcept>
#include <string>
#include <vector>
#include <zlib.h>
using namespace std;using U=uint32_t;
void ok(bool b){if(!b)throw runtime_error("corrupt certificate");}
int main(int argc,char**argv){
 if(argc!=4){cerr<<"usage: parity Edges.gz Parity.gz cycles.bin\n";return 1;}
 gzFile f=gzopen(argv[1],"rb");ok(f);U b[3];
 vector<array<U,2>> edges;vector<U>end,cycles;
 while(gzread(f,b,12)==12){
    U n=edges.size();ok(b[2]<=65536);edges.resize(n+b[2]);
    ok(gzread(f,edges.data()+n,b[2]*8)==int(b[2]*8));end.push_back(edges.size());cycles.push_back(b[1]);
 }
 ok(gzclose(f)==Z_OK);ok(edges.size()==1494108);
 vector<U> pos(edges.size(),UINT32_MAX),len(edges.size()),values;
 f=gzopen(argv[2],"rb");ok(f);
 while(gzread(f,b,8)==8){
    U i=b[0],n=b[1],p=values.size();ok(i<edges.size()&&n<2048&&pos[i]==UINT32_MAX);
    pos[i]=p;len[i]=n;values.resize(p+n);ok(gzread(f,values.data()+p,n*4)==int(n*4));
 }
 ok(gzclose(f)==Z_OK);ok(values.size()==5240862);
 ifstream cert(argv[3],ios::binary);
 auto get=[&](){U x;ok(bool(cert.read((char*)&x,4)));return x;};
 vector<unsigned char> seen(75679),odd(75679),busy(75679);
 vector<U> touched,labels;vector<bool>pivot(edges.size()),used(edges.size());
 U active=0,last=0,prior=0,nnz=0,first1=0,first64=0,first96=0,support=0;
 cout<<"checkpoint,raw,cycles,active_rows,guaranteed_nullity,nonzeros,cycle_support\n";
 for(U k=0;k<end.size();k++){
    for(U c=prior;c<cycles[k];c++){
        U n=get();ok(n&&n<=edges.size());U lead=get();ok(lead<end[k]&&(k==0||lead>=end[k-1])&&(!c||lead>last));
        last=lead;pivot[lead]=true;labels.clear();touched.clear();
        for(U j=0;j<n;j++){
            U e=j?get():lead;
            ok(e<edges.size()&&(!j||(e<lead&&!pivot[e]))&&pos[e]!=UINT32_MAX);
            if(!used[e]){used[e]=true;support++;}
            labels.push_back(edges[e][0]);labels.push_back(edges[e][1]);
            for(U p=pos[e];p<pos[e]+len[e];p++){
                U r=values[p];ok(r<odd.size());
                if(!busy[r]){busy[r]=1;touched.push_back(r);}
                odd[r]^=1;
            }
        }
        sort(labels.begin(),labels.end());
        for(U j=0;j<labels.size();j+=2)ok(labels[j]==labels[j+1]);
        for(U r:touched){
            if(odd[r]){nnz++;if(!seen[r]){active++;seen[r]=1;}}
            busy[r]=0;odd[r]=0;
        }
        if(!first1&&c+1>=active+1)first1=lead+1;
        if(!first64&&c+1>=active+64)first64=lead+1;
        if(!first96&&c+1>=active+96)first96=lead+1;
    }
    prior=cycles[k];
    cout<<k+1<<','<<end[k]<<','<<prior<<','<<active<<','<<(prior>active?prior-active:0)<<','<<nnz<<','<<support<<'\n';
 }
 ok(cert.peek()==EOF);ok(support==216036&&prior==76129);
 cerr<<prior<<" witnesses verified. First guaranteed 1, 64 and 96 dependencies at raw counts "<<first1<<", "<<first64<<", "<<first96<<".\n";
}
