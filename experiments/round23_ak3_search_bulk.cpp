// Streaming lookup. Fingerprint inequality certifies inequality. A positive
// fingerprint is only a candidate and must be resolved against exact words.
#define ROUND23_FRAME_LIBRARY
#define ROUND23_RUNS_LIBRARY
#include "round23_ak3_search_frame.cpp"
#include "round23_ak3_search_runs.cpp"
#include <cstdint>
using H=uint64_t;
static H bytes(const string& s){
    H h=14695981039346656037ULL;
    for(unsigned char c:s){h^=c;h*=1099511628211ULL;}
    return h;
}
static H rolled(const string& w){
    const H base=1000000007;
    H best=~H(0);
    for(const auto& s:{w,inverse(w)}){
        H h=0,power=1;
        for(unsigned char c:s){h=h*base+c;power*=base;}
        for(unsigned char c:s){best=min(best,h);h=h*base+c*(1-power);}
    }
    return best^((w.size()+7)*0x9e3779b97f4a7c15ULL);
}
static H rolling_pair(const Words& p){
    H a=rolled(p[0]),b=rolled(p[1]);
    if(b<a)swap(a,b);
    return a*(b|1ULL)+b*0xd6e8feb86659fd93ULL;
}
static Words rename_letters(Words p,char x,char y){
    for(auto& s:p)for(char& c:s){
        char image=tolower(c)=='x'?x:y;c=isupper(c)?invchar(image):image;
    }
    return p;
}
static void canon_words(Words& p){
    for(auto& w:p)w=round01::canonical_reduced(w);
}
static H first_key(const Words& canonical){
    return bytes(min(canonical[0],canonical[1])+"\t"+max(canonical[0],canonical[1]));
}
using Near=unordered_map<string,map<int,string>>;
static int build(string prefix,string input){
    array<vector<H>,3> keys;Near near;ifstream r(input);Words p;
    while(r>>p[0]>>p[1]){
        Words f=frame(p),g=normalize_mark(p);
        for(char x:string("xXyY"))for(char y:string("xXyY")){
            if(tolower(x)==tolower(y))continue;
            auto marked=rename_letters(f,x,y);canon_words(marked);
            keys[0].push_back(first_key(marked));
            keys[1].push_back(rolling_pair(rename_letters(g,x,y)));
            auto literal=rename_letters(p,x,y);canon_words(literal);
            keys[2].push_back(first_key(literal));
            for(int i:{0,1})if(marked[i].size()>=107)
                near[marked[i]].try_emplace(marked[1-i].size(),p[0]+" "+p[1]);
        }
    }
    if(!r.eof()||keys[0].empty())return 2;
    ofstream data(prefix+".bin",ios::binary);
    for(auto& v:keys){
        sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());
        H n=v.size();data.write(reinterpret_cast<char*>(&n),sizeof n);
        data.write(reinterpret_cast<char*>(v.data()),n*sizeof(H));
    }
    ofstream nfile(prefix+".near");
    for(auto& [u,lens]:near)for(auto& [length,source]:lens)nfile<<u<<' '<<length<<' '<<source<<'\n';
    return !data||!nfile;
}
static int scan(string prefix,string input){
    array<vector<H>,3> keys;ifstream data(prefix+".bin",ios::binary);
    for(auto& v:keys){
        H n=0;data.read(reinterpret_cast<char*>(&n),sizeof n);
        if(n==0||n>500000000)throw runtime_error("index length");
        v.resize(n);data.read(reinterpret_cast<char*>(v.data()),n*sizeof(H));
    }
    if(!data)return 2;
    ifstream nfile(prefix+".near");Near near;Words p;string u;int length;
    while(nfile>>u>>length>>p[0]>>p[1])near[u].emplace(length,p[0]+" "+p[1]);
    if(!nfile.eof())return 2;
    ifstream f(input);size_t n=0;array<size_t,3> hits{};
    using Score=tuple<int,string,string,string>;set<Score> best;
    while(f>>p[0]>>p[1]){
        ++n;auto a=frame(p);canon_words(a);auto g=normalize_mark(p);
        auto l=p;canon_words(l);
        array<H,3> values{first_key(a),rolling_pair(g),first_key(l)};
        for(int i=0;i<3;++i)if(binary_search(keys[i].begin(),keys[i].end(),values[i])){
            if(hits[i]++<3)cerr<<"candidate "<<i<<' '<<p[0]<<' '<<p[1]<<'\n';
        }
        for(int i:{0,1}){
            int len=a[i].size();if(len<107||(best.size()==5&&-len>get<0>(*best.rbegin())))continue;
            auto it=near.find(a[i]);if(it==near.end())continue;
            auto jt=it->second.find(a[1-i].size());if(jt==it->second.end())continue;
            best.emplace(-len,p[0]+" "+p[1],jt->second,a[i]);
            if(best.size()>5)best.erase(prev(best.end()));
        }
    }
    if(!f.eof()||!n)return 2;
    cout<<"{\"rows\":"<<n<<",\"euclidean\":"<<hits[0]<<",\"subtractive\":"<<hits[1]<<",\"signed\":"<<hits[2]<<",\"closest\":[";
    bool comma=false;
    for(auto& [neg,a,b,c]:best){
        cout<<(comma?",":"")<<"[0,"<<-neg<<",\""<<a<<"\",\""<<b<<"\",\""<<c<<"\"]";comma=true;
    }
    cout<<"]}\n";return 0;
}
int main(int argc,char**argv){
    if(argc!=4)return 2;
    return string(argv[1])=="build"?build(argv[2],argv[3]):scan(argv[2],argv[3]);
}
