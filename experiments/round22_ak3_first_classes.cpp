// Enumerate all rotated products with a short relative word, freely minimize,
// and assign the smallest connector length at which each cyclic class appears.
#include <algorithm>
#include <iostream>
#include <map>
#include <string>
#include <vector>
using namespace std;
string rotate_word(const string& w,int i){return w.substr(i)+w.substr(0,i);}
string cyclic_class(const string& word){
    string s;
    for(char c:word){if(!s.empty() && s.back()==(c^32))s.pop_back();else s.push_back(c);}
    size_t a=0,b=s.size();while(b>a+1 && s[a]==(s[b-1]^32)){++a;--b;}
    string z=s.substr(a,b-a),best=z;
    for(int i=1;i<int(z.size());++i)best=min(best,rotate_word(z,i));
    return best;
}
int main(int argc,char**argv){
    if(argc!=2)return 2;int r=stoi(argv[1]);string a,b;
    while(cin>>a>>b){
        map<string,int> seen;vector<string> shell{""};
        for(int d=0;d<=r;++d){
            vector<string> next;
            for(auto& g:shell){
                string inv;for(auto it=g.rbegin();it!=g.rend();++it)inv+=char(*it^32);
                for(int i=0;i<int(a.size());++i)for(int j=0;j<int(b.size());++j)
                    seen.emplace(cyclic_class(rotate_word(a,i)+g+rotate_word(b,j)+inv),d);
                if(d<r)for(char c:string("xXyY"))if(g.empty()||g.back()!=(c^32))next.push_back(g+c);
            }
            shell.swap(next);
        }
        cout<<seen.size()<<'\n';for(auto& [s,d]:seen)cout<<d<<' '<<s<<'\n';
    }
}
