// Restore the signed ambient frame on the equations themselves. No finite-group screen.
#include <algorithm>
#include <array>
#include <cctype>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <sstream>
#include <string>
#include <vector>
using Pair=std::array<std::string,2>;
char flip(char c){return std::islower(c)?std::toupper(c):std::tolower(c);}
std::string inv(std::string w){std::reverse(w.begin(),w.end());for(auto& c:w)c=flip(c);return w;}
void append(std::string& u,const std::string& v){for(char c:v){if(!u.empty()&&u.back()==flip(c))u.pop_back();else u+=c;}}
Pair pair(std::string u,std::string v){return u<v?Pair{u,v}:Pair{v,u};}
struct Mark{std::array<std::string,8> alphabet;int side,depth;std::array<int,8> ex;};
int code(char c){return std::string("aAbBxXyY").find(c);}
std::string eval(const std::string& w,const Mark& m){
    std::string v;for(char c:w)append(v,m.alphabet[code(c)]);return v;
}
std::array<int,2> ex(std::string w){
    std::array<int,2> v{};for(char c:w){v[0]+=(c=='x')-(c=='X');v[1]+=(c=='y')-(c=='Y');}return v;
}
int main(int argc,char** argv){
    if(argc!=2)return 1;
    int budget=18-(std::getenv("AC_INTERVAL_WIDTH")?std::stoi(std::getenv("AC_INTERVAL_WIDTH")):9);
    std::vector<Mark> marks;
    for(int side=0;side<2;side++){
        Pair start=side?pair("x","y"):pair("xxxYYYY","xyxYXY");
        std::map<Pair,int> distance{{start,0}};std::set<Pair> layer{start};
        for(int d=1;d<=4;d++){
            std::set<Pair> next;
            for(auto p:layer)for(int i=0;i<2;i++){
                auto save=[&](std::string w){auto q=pair(w,p[1-i]);if(distance.emplace(q,d).second)next.insert(q);};
                save(inv(p[i]));
                for(char c:std::string("xXyY")){std::string w(1,c);append(w,p[i]);append(w,std::string(1,flip(c)));save(w);}
                for(auto v:{p[1-i],inv(p[1-i])}){auto w=p[i];append(w,v);save(w);}
            }
            layer.swap(next);
        }
        for(auto& [p,d]:distance)for(int i=0;i<2;i++)for(char x:std::string("xXyY"))for(char y:std::string("xXyY"))if(std::tolower(x)!=std::tolower(y)){
            std::string sx(1,x),sy(1,y);
            Mark m{{p[i],inv(p[i]),p[1-i],inv(p[1-i]),sx,inv(sx),sy,inv(sy)},side,d,{}};
            for(int k=0;k<4;k++){auto v=ex(m.alphabet[2*k]);m.ex[2*k]=v[0];m.ex[2*k+1]=v[1];}
            marks.push_back(m);
        }
    }
    std::map<std::string,std::vector<unsigned>> cache;
    std::array<std::map<Pair,int>,2> queries;
    std::string line;
    while(std::getline(std::cin,line)){
        std::istringstream in(line);std::string a,b,w;in>>a>>b;std::vector<std::string> rels;
        while(in>>w)rels.push_back(w);
        std::stable_sort(rels.begin(),rels.end(),[](const auto& u,const auto& v){return u.size()<v.size();});
        w=rels.empty()?"":rels[0];
        auto [it,fresh]=cache.try_emplace(w);
        if(fresh){
            int e[4]={};for(char c:w)e[code(c)/2]+=std::islower(c)?1:-1;
            for(unsigned j=0;j<marks.size();j++){
                auto& m=marks[j];int x=0,y=0;
                for(int k=0;k<4;k++){x+=e[k]*m.ex[2*k];y+=e[k]*m.ex[2*k+1];}
                if(x==0&&y==0&&eval(w,m).empty())it->second.push_back(j);
            }
        }
        for(auto j:it->second){
            auto& m=marks[j];bool ok=true;
            for(size_t k=1;k<rels.size();k++)if(!eval(rels[k],m).empty()){ok=false;break;}
            if(ok){auto p=pair(eval(a,m),eval(b,m));int& n=queries[1-m.side][p];n=std::max(n,budget-m.depth);}
        }
    }
    for(int i=0;i<2;i++){
        std::ofstream f(std::string(argv[1])+(i?"-basis.txt":"-ak.txt"));
        for(auto& [p,n]:queries[i])f<<n<<" "<<p[0]<<" "<<p[1]<<"\n";
    }
    std::cout<<"{\"labelled_marks\":"<<marks.size()<<",\"query_counts\":["<<queries[0].size()<<","<<queries[1].size()<<"]}\n";
}
