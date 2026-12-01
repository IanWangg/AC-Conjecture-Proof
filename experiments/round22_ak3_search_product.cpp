// Independent rotation-product check against the mechanical word of the slope.
#include <algorithm>
#include <fstream>
#include <iostream>
#include <numeric>
#include <string>
using std::string;
string inverse(string s) {
    std::reverse(s.begin(),s.end());
    for (char &c:s) c^=32;
    return s;
}
bool product(const string &a,const string &b) {
    string sum=a+b;
    auto exponent=[&](char g) {
        return int(std::count(sum.begin(),sum.end(),g))-int(std::count(sum.begin(),sum.end(),char(g^32)));
    };
    int x=exponent('x'),y=exponent('y'),n=abs(x)+abs(y);
    if(std::gcd(x,y)!=1) return false;
    string slope;
    for(int i=0;i<n;++i)
        slope+=((i+1)*abs(y)/n!=i*abs(y)/n) ? (y>0?'y':'Y') : (x>0?'x':'X');
    slope+=slope;
    string stack;
    stack.reserve(sum.size());
    for(size_t i=0;i<a.size();++i) {
        string u=a.substr(i)+a.substr(0,i);
        for(size_t j=0;j<b.size();++j) {
            stack=u;
            for(size_t k=0;k<b.size();++k) {
                char c=b[(j+k)%b.size()];
                if(!stack.empty() && stack.back()==(c^32)) stack.pop_back();
                else stack.push_back(c);
            }
            size_t lo=0,hi=stack.size();
            while(hi>lo+1 && stack[lo]==(stack[hi-1]^32)) { ++lo; --hi; }
            if(hi-lo==size_t(n) && slope.find(stack.substr(lo,n))!=string::npos) return true;
        }
    }
    return false;
}
int main(int argc,char **argv) {
    if(argc!=2) return 2;
    std::ifstream in(argv[1]);
    string a,b;
    size_t rows=0,hits=0;
    while(in>>a>>b) { ++rows; hits+=product(a,b)||product(a,inverse(b)); }
    if(!in.eof()||!rows) return 2;
    std::cout<<"{\"rows\":"<<rows<<",\"hits\":"<<hits<<"}\n";
}
