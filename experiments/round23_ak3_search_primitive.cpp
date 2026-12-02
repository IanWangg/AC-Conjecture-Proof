// Independent coordinate tests: exact Whitehead length versus primitive slope.
#define AC_ROUND01_COMPONENT_LIBRARY
#include "round01_ak3_cyclic_component.cpp"
#include <array>
#include <cassert>
#include <numeric>
#include <set>
static string shear_word(const string& w,char g,char s){
    string raw;
    for(char c:w){
        if(c==invchar(g))raw+=invchar(s);
        raw+=c;
        if(c==g)raw+=s;
    }
    return cyclic(raw);
}
static int minimum_length(string w){
    string_view alpha="xXyY";
    while(w.size()>1){
        int adjacent[4][4]={},count[4]={};
        int prev=alpha.find(w.back());
        for(char c:w){
            int k=alpha.find(c);++count[k];++adjacent[prev][k];prev=k;
        }
        int best=0,receiver=-1,tail=-1;
        for(int g:{0,2})for(int s:{2-g,3-g}){
            int delta=count[g]+count[g+1]-2*(adjacent[g][s^1]+adjacent[s][g+1]);
            if(delta<best){best=delta;receiver=g;tail=s;}
        }
        if(receiver<0)break;
        auto shorter=shear_word(w,alpha[receiver],alpha[tail]);
        assert(int(shorter.size())==int(w.size())+best);
        w=move(shorter);
    }
    return w.size();
}
static bool slope(const string& w){
    int a=0,b=0;
    for(char c:w){
        a+=(c=='x')-(c=='X');b+=(c=='y')-(c=='Y');
    }
    char x=a<0?'X':'x',y=b<0?'Y':'y';
    a=abs(a);b=abs(b);int n=a+b;
    if(n!=int(w.size())||gcd(a,b)!=1)return false;
    string model;
    for(int k=0;k<n;++k)model+=((k+1)*b/n>k*b/n)?y:x;
    return (model+model).find(w)!=string::npos;
}
#ifndef ROUND23_PRIMITIVE_LIBRARY
int main(){
    for(auto w:bridges(6)){
        if(w.empty()||cyclic(w)!=w)continue;
        assert((minimum_length(w)==1)==slope(w));
    }
    assert(minimum_length("XyyXyyXy")==1);
    unordered_map<string,int> cache;
    auto get=[&](const string& w){
        auto it=cache.find(w);if(it!=cache.end())return it->second;
        int len=minimum_length(w);
        assert((len==1)==slope(w));
        if(cache.size()>1000000)cache.clear();
        cache.emplace(w,len);return len;
    };
    string a,b;map<int,size_t> hist;
    while(cin>>a>>b){
        int l=min(get(a),get(b));++hist[l];
        if(l==1)cerr<<"primitive coordinate: "<<a<<" "<<b<<"\n";
    }
    if(!cin.eof()||hist.empty())return 2;
    cout<<"{";
    bool comma=false;for(auto [l,n]:hist){cout<<(comma?",":"")<<'"'<<l<<"\":"<<n;comma=true;}
    cout<<"}\n";
}
#endif
