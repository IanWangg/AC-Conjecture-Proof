// Glue two marked cores at each pair of vertices, and test their fibre-square homology.
#define ROUND22_ORBIT_LIBRARY
#include "round22_ak3_orbit_check.cpp"
string invcomp(string w){reverse(w.begin(),w.end());for(char& c:w)c^=32;return w;}
string redcomp(const string& w){string q;for(char c:w){if(!q.empty() && q.back()==(c^32))q.pop_back();else q+=c;}return q;}
int main(){string line;while(getline(cin,line)){
    istringstream in(line);string name,mode;int f,sn;in>>name>>mode>>f>>sn;
    vector<string> signs(sn);for(auto& s:signs)in>>s;
    struct Data{vector<string> paths,terms;string labels;};Data d[2];
    for(auto& a:d){int n,k;in>>n;a.paths.resize(n);for(auto& s:a.paths){in>>s;if(s==".")s="";}in>>k>>a.labels;a.terms.resize(k);for(auto& t:a.terms)in>>t;}
    vector<int> totals(sn);int count=0;
    for(size_t i=0;i<d[0].paths.size();++i)for(size_t j=0;j<d[1].paths.size();++j){
        string g=redcomp(d[0].paths[i]+invcomp(d[1].paths[j]));string labs=d[0].labels+d[1].labels;
        vector<string> ts=d[0].terms;for(auto& q:d[1].terms)ts.push_back(redcomp(g+q+invcomp(g)));
        size_t p=labs.find('p');if(p>=labs.size())throw logic_error("missing primitive");swap(ts[p],ts.back());swap(labs[p],labs.back());labs.pop_back();
        Loops h(ts);++count;for(size_t k=0;k<signs.size();++k)if(compatible(h,mode,f,signs[k],labs)){
            if(totals[k]++<2)cout<<"candidate "<<name<<" "<<i<<" "<<j<<" "<<signs[k]<<"\n";}
    }
    cout<<"summary "<<name<<" "<<count;for(auto t:totals)cout<<" "<<t;cout<<endl;
}}
