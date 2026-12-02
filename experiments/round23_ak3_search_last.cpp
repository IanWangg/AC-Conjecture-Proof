// Solve the three oriented cuffs by reconstructing the middle-size cuff
// from the shortest cuff and a cut of the longest cuff.
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <numeric>
#include <string>
using namespace std;
static string inv(string w){reverse(w.begin(),w.end());for(char& c:w)c^=32;return w;}
static bool solve(array<string,3> t){
    sort(t.begin(),t.end(),[](auto& a,auto& b){return a.size()<b.size();});
    auto& a=t[0];auto& b=t[1];string w=inv(t[2]);
    string aa=a+a,bb=b+b,ww=w+w;
    int n=a.size(),m=b.size(),L=w.size(),diff=L-n-m;
    if(diff%2)return false;
    int cut=max(0,-diff/2),gap=max(0,diff/2),x=n-cut;
    assert(cut<=n&&x>0);
    for(int i=0;i<n;++i){
        string arc=aa.substr(i,x);
        for(size_t j=ww.find(arc);j<size_t(L);j=ww.find(arc,j+1)){
            if(gap){
                auto v=ww.substr(j+n+gap,m);
                if(bb.find(v)!=string::npos && ww.compare(j+n+gap+m,gap,inv(ww.substr(j+n,gap)))==0)return true;
            }else{
                auto needed=inv(aa.substr(i+x,cut))+ww.substr(j+x,L-x);
                if(bb.find(needed)!=string::npos)return true;
            }
        }
    }
    return false;
}
static pair<int,int> expvec(const string& w){int x=0,y=0;for(char c:w){x+=(c=='x')-(c=='X');y+=(c=='y')-(c=='Y');}return {x,y};}
static bool step(const string& a,const string& b){
    auto [x,y]=expvec(a);auto [u,v]=expvec(b);
    for(int sign:{1,-1}){
        int i=x+sign*u,j=y+sign*v,n=abs(i)+abs(j);assert(gcd(abs(i),abs(j))==1);
        string slope;
        for(int k=0;k<n;++k)
            slope+=(k+1)*abs(j)/n>k*abs(j)/n?(j>0?'y':'Y'):(i>0?'x':'X');
        if(solve({a,sign>0?b:inv(b),inv(slope)}))return true;
    }
    return false;
}
int main(int argc,char**argv){
    if(argc!=2)return 2;
    assert(solve({"x","y",inv("xyxxyXXY")})&&step("yyyXX","yxYXyyX"));
    ifstream f(argv[1]);size_t n=0,hits=0;string a,b;
    while(f>>a>>b){++n;if(step(a,b)){++hits;cerr<<a<<' '<<b<<'\n';}}
    cout<<"{\"rows\":"<<n<<",\"hits\":"<<hits<<"}\n";
    return !f.eof()||!n;
}
