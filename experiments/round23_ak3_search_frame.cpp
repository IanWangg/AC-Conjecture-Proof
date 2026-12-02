// Mark each ordered unimodular pair by its abelian basis. Index all reverse signs.
#define AC_ROUND01_COMPONENT_LIBRARY
#include "round01_ak3_cyclic_component.cpp"
#include <cassert>
#include <array>
#include <set>
using Words = array<string,2>;
static int exponent(const string& w, char g) {
    return count(w.begin(),w.end(),g)-count(w.begin(),w.end(),invchar(g));
}
static string power(char g,int e){return string(abs(e), e<0?invchar(g):g);}
static Words image(Words p, string x,string y) {
    const array<string,4> table{x,inverse(x),y,inverse(y)};
    for(auto& w:p){
        string s;
        for(char c:w)s+=table[string_view("xXyY").find(c)];
        w=cyclic(s);
    }
    return p;
}
static Words frame(Words p) {
    int a=exponent(p[0],'x'), b=exponent(p[0],'y');
    while(b) {
        int q=a/b;
        p=image(p,"y","x"+power('y',-q));
        int r=a-q*b; a=b;b=r;
    }
    assert(abs(a)==1);
    if(a<0)p=image(p,"X","y");
    int c=exponent(p[1],'x'),d=exponent(p[1],'y');
    assert(abs(d)==1);
    return image(p,"x",power('x',-c*d)+power('y',d));
}
static string code(Words p){
    for(auto& w:p)w=round01::canonical_reduced(w);
    if(p[1]<p[0])swap(p[0],p[1]);
    return p[0]+"\t"+p[1];
}
using Index=unordered_map<string,string>;
static void insert_orbit(Index& idx,Words p,const string& source){
    for(char x:string("xXyY"))for(char y:string("xXyY")){
        if(tolower(x)==tolower(y))continue;
        idx.emplace(code(image(p,string(1,x),string(1,y))),source);
    }
}
#ifndef ROUND23_FRAME_LIBRARY
int main(int argc,char**argv){
    if(argc!=2)return 2;
    Index framed,signed_pairs,control;
    insert_orbit(control,frame({"xy","y"}),"basis");
    assert(control.count(code(frame({"x","y"}))));
    ifstream rev(argv[1]); Words p;
    while(rev>>p[0]>>p[1]){
        string raw=code(p);
        insert_orbit(framed,frame(p),raw);
        insert_orbit(signed_pairs,p,raw);
    }
    if(!rev.eof()||signed_pairs.empty())return 2;
    unordered_map<string,map<int,string>> lengths;
    for(const auto& entry:framed){
        size_t k=entry.first.find('\t');
        string a=entry.first.substr(0,k),b=entry.first.substr(k+1);
        lengths[a].try_emplace(b.size(),entry.second);
        lengths[b].try_emplace(a.size(),entry.second);
    }
    using Score=tuple<int,int,string,string,string>;
    set<Score> best;
    size_t n=0,ambient=0,signs=0;
    while(cin>>p[0]>>p[1]){
        ++n;
        if(signed_pairs.count(code(p)))++signs;
        Words normalized=frame(p);
        for(auto& v:normalized)v=round01::canonical_reduced(v);
        for(int i:{0,1}){
            const auto& shared=normalized[i];
            auto row=lengths.find(shared);
            if(row==lengths.end())continue;
            int length=normalized[1-i].size();
            auto next=row->second.lower_bound(length);
            auto add=[&](auto j){
                int gap=abs(j->first-length), neg=-int(shared.size());
                if(best.size()==5 && make_pair(gap,neg)>make_pair(get<0>(*best.rbegin()),get<1>(*best.rbegin())))return;
                best.emplace(gap,neg,p[0]+" "+p[1],j->second,shared);
                if(best.size()>5)best.erase(prev(best.end()));
            };
            if(next!=row->second.end())add(next);
            if(next!=row->second.begin())add(prev(next));
        }
        auto it=framed.find(code(normalized));
        if(it!=framed.end()){
            ++ambient;
            if(ambient<=20)cerr<<code(p)<<" => "<<it->second<<'\n';
        }
    }
    if(!cin.eof()||!n)return 3;
    cout<<"{\"rows\":"<<n<<",\"ambient\":"<<ambient<<",\"signed\":"<<signs<<",\"closest\":[";
    bool comma=false;
    for(auto& [gap,neg,f,r,u]:best){
        auto literal=r; replace(literal.begin(),literal.end(),'\t',' ');
        cout<<(comma?",":"")<<"["<<gap<<","<<-neg<<",\""<<f<<"\",\""<<literal<<"\",\""<<u<<"\"]";
        comma=true;
    }
    cout<<"]}\n";
}
#endif
