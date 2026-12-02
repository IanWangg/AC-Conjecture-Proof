// Independent product test: multiply literal rotations. Use the largest cuff
// as one input: a positive gap between its axis and the other input would
// make the remaining output strictly longer than this largest cuff.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <string>
using namespace std;
using Triple=array<string,3>;
static char flip(char c){return c^32;}
static string inv(string w){reverse(w.begin(),w.end());for(auto& c:w)c=flip(c);return w;}
static bool contact(Triple t){
    sort(t.begin(),t.end(),[](auto& a,auto& b){return a.size()<b.size();});
    const auto& a=t[2]; const auto& b=t[0]; const auto& c=t[1];
    string doubled=c+c,opposite=inv(doubled);
    string aa=a+a;
    for(auto orient:{b,inv(b)}){
        string bb=orient+orient;
        for(size_t i=0;i<a.size();++i)for(size_t j=0;j<b.size();++j){
            // Both original rotations are already cyclically reduced.
            size_t l=0,h=0;
            while(l<b.size()&&aa[i+a.size()-1-l]==flip(bb[j+l]))++l;
            while(h+l<b.size()&&aa[i+h]==flip(bb[j+b.size()-1-h]))++h;
            auto start=i+h,end=i+a.size()-l;
            if(l+h==b.size()){
                while(end>start+1&&aa[start]==flip(aa[end-1])){++start;--end;}
            }
            if(end-start+b.size()-l-h!=c.size())continue;
            string word=aa.substr(start,end-start)+bb.substr(j+l,b.size()-l-h);
            if(doubled.find(word)!=string::npos||opposite.find(word)!=string::npos)return true;
        }
    }
    return false;
}
#ifndef ROUND23_CONTACT_LIBRARY
int main(){
    assert(contact({"x","y","xy"}));
    assert(contact({"x","y","xyxxyXXY"}));
    size_t count=0,hits=0; Triple p;
    while(cin>>p[0]>>p[1]>>p[2]){++count;if(contact(p))++hits;}
    cout<<"{\"triples\":"<<count<<",\"hits\":"<<hits<<"}\n";
}
#endif
