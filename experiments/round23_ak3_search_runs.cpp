// Independent necessary ambient invariant. Nielsen reduce the first row by
// subtracting the smaller coordinate, then fix the second row. Ignore signs
// and ordering of cyclic runs in both marked words.
#include <algorithm>
#include <array>
#include <cassert>
#include <cctype>
#include <fstream>
#include <iostream>
#include <set>
#include <string>
#include <vector>
using namespace std;
using Pair=array<string,2>;
static char flip(char c){return islower(c)?toupper(c):tolower(c);}
static int expn(const string& w,char s){return count(w.begin(),w.end(),s)-count(w.begin(),w.end(),flip(s));}
static void replace(Pair& p,string x,string y){
    array<string,4> im={x,x,y,y};
    for(int k:{1,3}){
        reverse(im[k].begin(),im[k].end());
        for(char& c:im[k])c=flip(c);
    }
    for(auto& w:p){
        string v;
        for(char c:w)for(char t:im[string("xXyY").find(c)]){
            if(!v.empty()&&flip(t)==v.back())v.pop_back();
            else v.push_back(t);
        }
        size_t l=0,r=v.size();
        while(r>l+1&&v[l]==flip(v[r-1])){++l;--r;}
        w=v.substr(l,r-l);
    }
}
static Pair normalize_mark(Pair p){
    int a=expn(p[0],'x'),b=expn(p[0],'y');
    while(a&&b){
        char adjust=a*b>0?'Y':'y';
        if(abs(a)>=abs(b)){
            replace(p,"x",a*b>0?"Xy":"xy");
            a+=a*b>0?-b:b;
        }else{
            replace(p,string(1,adjust)+"x","y");
            b+=a*b>0?-a:a;
        }
    }
    if(!a)replace(p,"y","x");
    if(expn(p[0],'x')<0)replace(p,"X","y");
    int c=expn(p[1],'x'),d=expn(p[1],'y');
    assert(abs(d)==1);
    replace(p,"x",string(1,d<0?'Y':'y')+string(abs(c),c*d<0?'x':'X'));
    assert(expn(p[0],'x')==1&&expn(p[1],'x')==0&&expn(p[1],'y')==1);
    return p;
}
static string pattern(Pair p){
    p=normalize_mark(p);
    Pair keys;
    for(int i=0;i<2;++i){
        auto& w=p[i];vector<int> runs{1};
        for(size_t j=1;j<w.size();++j){
            if(w[j]==w[j-1])++runs.back();
            else runs.push_back(1);
        }
        if(runs.size()>1&&w.front()==w.back()){runs.front()+=runs.back();runs.pop_back();}
        sort(runs.begin(),runs.end());
        for(int n:runs)keys[i]+=to_string(n)+",";
    }
    sort(keys.begin(),keys.end());
    return keys[0]+"|"+keys[1];
}
#ifndef ROUND23_RUNS_LIBRARY
int main(int argc,char**argv){
    if(argc!=3)return 2;
    assert(pattern({"y","xy"})==pattern({"X","Y"}));
    ifstream rev(argv[1]);ofstream candidates(argv[2]);set<string> shapes;
    Pair p;
    while(rev>>p[0]>>p[1])shapes.insert(pattern(p));
    if(!rev.eof()||shapes.empty())return 2;
    size_t total=0,passed=0;
    while(cin>>p[0]>>p[1]){
        ++total;
        if(shapes.count(pattern(p))){++passed;candidates<<p[0]<<'\t'<<p[1]<<'\n';}
    }
    cout<<"{\"rows\":"<<total<<",\"survivors\":"<<passed<<"}\n";
    return !cin.eof()||!candidates;
}
#endif
