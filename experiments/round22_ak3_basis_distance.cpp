// Noncrossing matching on one rim with two colours of single-letter cuffs.
// For each interval and maximum number of unmatched y sites, minimize unmatched x sites.
#define main round22_ambient_entry
#include "round22_ak3_ambient.cpp"
#undef main
#include <algorithm>
#include <iostream>
#include <string>
#include <vector>
auto basis_vector(const std::string& w){return vector(w);}
using namespace std;
bool possible(const string& w,int X,int Y){
    int n=w.size(),m=Y+1,inf=X+1;
    std::vector<int> dp((n+1)*(n+1)*m,inf);
    auto at=[&](int i,int j,int y)->int&{return dp[(i*(n+1)+j)*m+y];};
    for(int i=0;i<=n;++i)for(int y=0;y<=Y;++y)at(i,i,y)=0;
    for(int d=1;d<=n;++d)for(int i=0,j=d;j<=n;++i,++j){
        bool xx=tolower(w[i])=='x';
        for(int y=!xx;y<=Y;++y)at(i,j,y)=min(inf,int(xx)+at(i+1,j,y-!xx));
        for(int k=i+1;k<j;++k)if(w[i]==(w[k]^32)){
            for(int a=0;a<=Y;++a){
                int left=at(i+1,k,a);if(left>X)continue;
                for(int b=0;b+a<=Y;++b)at(i,j,a+b)=min(at(i,j,a+b),left+at(k+1,j,b));
            }
        }
    }
    return at(0,n,Y)<=X;
}
int main(int argc,char**argv){
    if(argc>1 && string(argv[1])=="charts"){
        string u,v,ops;while(cin>>u>>v>>ops){
            Basis22 rows{u,v};auto [x,y]=basis_vector(u);auto [z,h]=basis_vector(v);
            M22 current{1,0,0,1},counts=current;
            if(ops!="-")for(char c:ops){int code=c-'0',i=code/2,sg=1-2*(code%2);
                for(int j=0;j<2;++j){current[j*2+i]+=sg*current[j*2+1-i];counts[j*2+i]+=counts[j*2+1-i];}}
            auto chart=lift22(multiply22(current,invert22({x,z,y,h})));
            for(int i=0;i<2;++i)cout<<canonical(product(sub22(rows[i],chart),{}))<<' '<<counts[i]<<' '<<counts[i+2]<<' ';
            cout<<'\n';
        }return 0;}
    string word;int x,y;while(cin>>word>>x>>y)cout<<possible(word,x,y)<<'\n'<<flush;}
