// Count marked intervals directly on both oriented copies of every circular cuff.
#include <algorithm>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
string inverse(string v){reverse(v.begin(),v.end());for(char&c:v)c^=32;return v;}
bool equal_at(string const&w,int i,string const&u){if(u.size()>w.size())return false;for(char c:u){if(w[i]!=c)return false;i=(i+1)%w.size();}return true;}
int main(){
 string a,b,g,p,donor;int k;while(cin>>a>>b>>g>>p>>donor>>k){
    string C=a+g+b+inverse(g);vector<int> seen(g.size());int count=0;
    for(int i=0;i<k;++i){int l,r;cin>>l>>r;string u=g.substr(l,r-l);bool good=true;
        for(int j=l;j<r;++j)if(seen[j]++)good=false;
        int index=0;for(auto w:{C,inverse(C),p,inverse(p),donor,inverse(donor)}){
            int hits=0;for(int h=0;h<int(w.size());++h)hits+=equal_at(w,h,u);
            good&=hits==int(index++<2);
        }
        if(good)++count;
    }cout<<count<<endl;
 }}
