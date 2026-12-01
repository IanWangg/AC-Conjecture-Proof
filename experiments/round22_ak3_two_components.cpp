// Enumerate every immersed bridge between two arbitrary finite marked cores.
// Input is the disjoint move-rule format shared with the frontier checker.
#define main round22_corridor_entry
#include "round22_ak3_corridors.cpp"
#undef main
#include <sstream>
int main(int argc,char**argv){
    int depth=argc>1?stoi(argv[1]):8;
    string line;while(getline(cin,line)){
        istringstream in(line);string name;int ncomp;in>>name>>ncomp;if(ncomp!=2)continue;
        Graph base;int split=0;
        for(int side=0;side<2;++side){
            int n,l;in>>n>>l;int off=base.size();if(side)split=off;base.resize(off+n,{-1,-1,-1,-1});
            for(int k=0;k<l;++k){int a,b;char c;in>>a>>c>>b;edge(base,off+a,code(c),off+b);}
        }
        vector<vector<Rule>> signs;int ns;in>>ns;signs.resize(ns);
        for(auto& choices:signs){int n;in>>n;choices.resize(n);for(auto& rule:choices){int m;in>>m;rule.resize(m);
            for(auto& move:rule){int k;in>>k;move.resize(k);for(auto& [a,b]:move)in>>a>>b;}}}
        if(!in)throw logic_error("chart input");
        vector<vector<long long>> counts(3*depth+3,vector<long long>(ns+1));int opens=0,candidates=0;
        auto test=[&](Ends& g,int row){bool yes=false;++counts[row][0];for(int s=0;s<ns;++s)if(g.any(signs[s])){++counts[row][s+1];yes=true;}return yes;};
        string alphabet="xXyY";auto check=[&](int a,int b,string w){
            for(size_t i=1;i<w.size();++i)if(w[i]==(w[i-1]^32))return;
            Ends f;f.g=base;int e=extend(f.g,a,w.substr(0,w.size()-1));edge(f.g,e,code(w.back()),b);
            if(test(f,depth+w.size())){if(candidates++<4)cout<<"candidate "<<name<<' '<<a<<' '<<b<<' '<<w<<'\n';}};
        function<void(int,int,string,string)> rec=[&](int a,int b,string p,string q){
            Ends h;h.g=base;h.frontier.insert(extend(h.g,a,p));h.frontier.insert(extend(h.g,b,q));
            if(!test(h,p.size()))return;string tail=q;reverse(tail.begin(),tail.end());for(char& c:tail)c^=32;
            check(a,b,p+tail);for(char c:alphabet)check(a,b,p+c+tail);
            if(int(p.size())==depth){if(++opens<=4 || argc>2)cout<<"open "<<name<<' '<<a<<' '<<b<<' '<<p<<' '<<q<<'\n';return;}
            for(char c:alphabet)if(c!=(p.back()^32))for(char d:alphabet)if(d!=(q.back()^32))rec(a,b,p+c,q+d);
        };
        for(int a=0;a<split;++a)for(int b=split;b<int(base.size());++b){
            for(int c=0;c<4;++c)if(base[a][c]<0){
                if(base[b][c^1]<0)check(a,b,alphabet.substr(c,1));
                for(int d=0;d<4;++d)if(base[b][d]<0)rec(a,b,alphabet.substr(c,1),alphabet.substr(d,1));
            }
        }
        cout<<"summary "<<name<<' '<<opens<<' '<<candidates;
        for(int i=0;i<int(counts.size());++i)if(counts[i][0]){cout<<' '<<i;for(auto n:counts[i])cout<<','<<n;}
        cout<<endl;
    }
}
