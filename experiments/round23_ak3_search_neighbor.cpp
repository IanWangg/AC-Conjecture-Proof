// All single products with arbitrary conjugators, modulo an ambient join.
#define ROUND23_FRAME_LIBRARY
#include "round23_ak3_search_frame.cpp"
using Triple=array<string,3>;
static bool oriented_triangle(string a,string b,string c){
    // Seek c as a product of the first two oriented conjugacy classes.
    if(exponent(a,'x')+exponent(b,'x')!=exponent(c,'x') ||
       exponent(a,'y')+exponent(b,'y')!=exponent(c,'y'))return false;
    int m=a.size(),n=b.size(),l=c.size();
    int k=(m+n-l)/2;
    if(k<0 || k>min(m,n) || 2*k!=m+n-l)return false;
    string aa=a+a,bb=b+b,cc=c+c;
    for(int i=0;i<m;++i){
        string overlap=inverse(aa.substr(i+m-k,k));
        for(int j=0;j<n;++j){
            if(bb.compare(j,k,overlap)!=0)continue;
            string rim=aa.substr(i,m-k)+bb.substr(j+k,n-k);
            if(cc.find(rim)!=string::npos)return true;
        }
    }
    return false;
}
static bool pants(Triple t){
    sort(t.begin(),t.end(),[](auto& a,auto& b){return a.size()<b.size();});
    auto [a,b,c]=t;
    int excess=int(c.size())-int(a.size()+b.size());
    if(excess>0){
        if(excess%2)return false;
        string cc=c+c,aa=a+a,bb=b+b;
        string ia=inverse(aa),ib=inverse(bb);
        for(size_t i=0;i<c.size();++i){
            string u=cc.substr(i,a.size()),q=cc.substr(i+a.size(),excess/2);
            string v=cc.substr(i+a.size()+q.size(),b.size());
            if((aa.find(u)!=string::npos||ia.find(u)!=string::npos)&&
               (bb.find(v)!=string::npos||ib.find(v)!=string::npos)&&
               cc.compare(i+a.size()+q.size()+b.size(),q.size(),inverse(q))==0)return true;
        }
        return false;
    }
    for(auto u:{a,inverse(a)})for(auto v:{b,inverse(b)})
        if(oriented_triangle(u,v,c))return true;
    return false;
}
#ifndef ROUND23_NEIGHBOR_LIBRARY
int main(int argc,char**argv){
    if(argc!=4)return 2;
    assert(pants({"x","y","xy"}));
    assert(pants({"x","y","xyxxyXXY"})); // freely cyclic, disjoint connector
    Index rev;
    ifstream reverse(argv[1]),forward(argv[2]);
    Words p;
    while(reverse>>p[0]>>p[1])insert_orbit(rev,frame(p),code(p));
    unordered_map<string,vector<string>> donors;
    for(auto& [key,src]:rev){
        size_t j=key.find('\t');string a=key.substr(0,j),b=key.substr(j+1);
        donors[a].push_back(b); donors[b].push_back(a);
    }
    set<Triple> candidates;
    size_t n=0,witnesses=0;
    while(forward>>p[0]>>p[1]){
        ++n; auto v=frame(p);
        for(int i:{0,1})for(auto s:{"y","Y"}){
            auto changed=i==0?image(v,string("x")+s,"y"):image(v,"x",string("y")+(s[0]=='y'?"x":"X"));
            for(auto& word:changed)word=round01::canonical_reduced(word);
            const auto found=donors.find(changed[1-i]);
            if(found==donors.end())continue;
            for(auto& t:found->second){
                Triple triple={changed[i],changed[1-i],t};
                if(candidates.insert(triple).second&&pants(triple)){
                    cerr<<"candidate "<<code(p)<<" => "<<rev.at(code({t,changed[1-i]}))<<'\n';
                    ++witnesses;
                }
            }
        }
    }
    if(!forward.eof()||!reverse.eof()||!n||rev.empty())return 2;
    ofstream out(argv[3]);
    for(const auto& [a,b,c]:candidates)out<<a<<'\t'<<b<<'\t'<<c<<'\n';
    cout<<"{\"rows\":"<<n<<",\"triples\":"<<candidates.size()<<",\"hits\":"<<witnesses<<"}\n";
}
#endif
