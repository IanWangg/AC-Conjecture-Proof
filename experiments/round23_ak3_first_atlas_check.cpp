// Assign the individual oriented cuffs, fold their based loops independently, and test the common donor word.
#define main lower_orbit_main
#include "round22_ak3_orbit_check.cpp"
#undef main
string backwards(string w){reverse(w.begin(),w.end());for(auto& c:w)c^=32;return w;}
int marking(Loops const& h,string t,string const& w){
 int v=0;while(t.size()>1 && (t.front()^32)==t.back()){v=h.move.at({v,t.front()}).first;t=t.substr(1,t.size()-2);}
 if(t.size()!=w.size())return -1;
 for(int i=0;i<int(t.size());++i){
    if(t.substr(i)+t.substr(0,i)==w)return v;v=h.move.at({v,t[i]}).first;
 }return -1;
}
bool test(Loops const& g,array<vector<int>,4> const& marks,int recv,string const& sg){
 // Enumerate bijections within each sign class; a literal inside/outside inversion is allowed.
 for(int global:{0,1}){
    vector<int> labels{2*(1-recv)+global};
    for(size_t i=1;i<sg.size();++i){int neg=global^(sg[i]=='-');labels.push_back(2*recv+neg);labels.push_back(2*(1-recv)+(neg^(sg[0]=='-')));}
    array<int,4> count{};for(int c:labels)++count[c];bool good=true;
    for(int c=0;c<4;++c)if(count[c]!=int(marks[c].size()))good=false;if(!good)continue;
    array<vector<int>,4> perm=marks;for(auto& a:perm)sort(a.begin(),a.end());set<vector<pair<int,int>>> tried;
    auto choose=[&](auto&&self,int c)->bool{
        if(c<4){do{if(self(self,c+1))return true;}while(next_permutation(perm[c].begin(),perm[c].end()));return false;}
        array<int,4> at{};vector<int> val;for(int k:labels)val.push_back(perm[k][at[k]++]);map<int,int> f;set<int> ends;
        for(int i=1;i<int(val.size());i+=2){
            auto [it,fresh]=f.emplace(val[i],val[i+1]);if((!fresh&&it->second!=val[i+1])||(fresh&&!ends.insert(val[i+1]).second))return false;
        }
        vector<pair<int,int>> m(f.begin(),f.end());if(!tried.insert(m).second)return false;vector<int> src,dst;
        for(auto [a,b]:m){src.push_back(a);dst.push_back(b);}vector<vector<int>> q{src};set<vector<int>> seen{src};
        for(size_t i=0;i<q.size();++i){if(q[i]==dst)return true;
            for(char c:string("xyXY")){vector<int> z;for(int v:q[i]){auto it=g.move.find({v,c});if(it==g.move.end())break;z.push_back(it->second.first);}
                if(z.size()==src.size()&&seen.insert(z).second)q.push_back(z);}
        }return false;
    };if(choose(choose,0))return true;
 }return false;
}

#ifndef ROUND23_PREFIX_ATLAS
int main(){
 string line;while(getline(cin,line)){istringstream in(line);string a,b,s;int f,k;in>>a>>b>>f>>s>>k;vector<string> terms(k);
    for(auto& v:terms)in>>v;Loops g(terms,false);array<vector<int>,4> points;
    for(auto t:terms)for(int i:{0,1})for(int sign:{0,1}){
        int p=marking(g,sign?backwards(t):t,i?b:a);if(p>=0)points[2*i+sign].push_back(p);}
    cout<<test(g,points,f,s)<<'\n';
 }
}

#endif
