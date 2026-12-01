// Explore the Hurwitz orbit of a supplied sphere, preserving every free equality.
#define AC_ROUND19_THREE_PRODUCTS_LIBRARY
#include "round19_ak3_three_products.cpp"
#include <random>
#include <sstream>
struct TermNode {int left=-1,right=-1,sign=1,stage=-1;};
struct Span {int start,end,stage,sign;};
struct Hurwitz {
    std::mt19937 rng{220122};
    std::vector<TermNode> nodes{{},{}};std::vector<Span> spans;
    string types;int stages=0;
    int flatten(int node,int direction,int pos){
        auto t=nodes[node];
        if(t.stage<0){char c=node?'y':'x';types+=direction>0?c:invert(c);return pos+1;}
        int end=pos;
        if(direction>0){end=flatten(t.left,1,end);end=flatten(t.right,t.sign,end);}
        else{end=flatten(t.right,-t.sign,end);end=flatten(t.left,-1,end);}
        spans.push_back({pos,end,t.stage,direction});return end;
    }
    void build(const string& mode,int first,const string& signs){
        int row[2]={0,1},i=0;
        for(size_t j=0;j<signs.size();++j){
            i=mode[std::min(j,mode.size()-1)]=='A'?first:1-first;
            nodes.push_back({row[i],row[1-i],signs[j]=='+'?1:-1,int(j)});row[i]=nodes.size()-1;
        }
        stages=signs.size();flatten(row[i],1,0);types+='p';
    }
    string prod(const Words& w,int a,int b)const{
        string z;for(int i=a;i<b;++i)for(char c:w[i]){
            if(!z.empty() && z.back()==invert(c))z.pop_back();else z+=c;
        }return z;
    }
    int metric(const string& a,const string& b)const{
        if(a==b)return 0;
        // Compare oriented cyclic 3-letter counts as well as length.
        std::array<int,64> diff{};
        auto code=[](char c){return (c=='X'?1:c=='y'?2:c=='Y'?3:0);};
        for(int s:{1,-1}){const auto& w=s==1?a:b;
            for(size_t i=0;i<w.size();++i)diff[16*code(w[i])+4*code(w[(i+1)%w.size()])+code(w[(i+2)%w.size()])]+=s;
        }
        int d=4+std::abs(int(a.size())-int(b.size()));for(int n:diff)d+=std::abs(n);return d;
    }
    std::pair<int,int> score(const Words& w)const{
        std::vector<Words> layers(stages);int energy=0,mismatch=0;
        for(auto& a:w)energy+=a.size();
        for(auto s:spans){
            auto z=prod(w,s.start,s.end);z=product(z,{});layers[s.stage].push_back(canonical(s.sign>0?z:inverse(z)));
        }
        for(auto& xs:layers)for(size_t i=1;i<xs.size();++i)mismatch+=metric(xs[0],xs[i]);
        return {mismatch,energy};
    }
    static string push(const string& a,const string& g){
        string out=g;
        for(auto part:{a,inverse(g)})for(char c:part){if(!out.empty() && out.back()==invert(c))out.pop_back();else out+=c;}
        return out;
    }
    void normalize(Words& w){
        while(true){
            int best=0;char bestc=0;
            for(char c:string("xXyY")){
                int gain=0;for(auto& s:w){if(s.empty())continue;
                    if(s.front()==c && s.back()==invert(c))gain+=2;
                    else if(s.front()!=c && s.back()!=invert(c))gain-=2;
                }
                if(gain>best){best=gain;bestc=c;}
            }
            if(!best)break;
            for(auto& s:w)s=push(s,string(1,invert(bestc)));
        }
    }
    void swap(Words& w,int i,int which){
        auto a=w[i],b=w[i+1];
        if(which){w[i]=push(b,a);w[i+1]=a;}else{w[i]=b;w[i+1]=push(a,inverse(b));}
    }
    bool change(Words& w){
        const int n=w.size();int a=rng()%n,b=rng()%n;if(a==b)return false;if(a>b)std::swap(a,b);
        if((rng()&1) && types[a]==types[b]){
            int sign=rng()&1;
            for(int j=b-1;j>a;--j)swap(w,j,sign);
            swap(w,a,rng()&1);
            for(int j=a+1;j<b;++j)swap(w,j,!sign);
        }else{
            if(b==n-1 && !a)return false;
            auto g=prod(w,a,b+1);if(rng()&1)g=inverse(g);
            for(int j=a;j<=b;++j)w[j]=push(w[j],g);
        }
        normalize(w);return true;
    }
    void search(Words w,int iterations){
        normalize(w);auto best=score(w);auto keep=w;uint64_t tried=0;
        auto cur=w;auto now=best;
        for(int t=0;t<iterations && best.first;++t){
            if(t%73==0){cur=keep;now=best;}
            auto next=cur;if(!change(next) || next==cur)continue;
            size_t energy=0;for(auto& s:next)energy+=s.size();
            if(energy>std::max<size_t>(1200,2*best.second))continue;
            ++tried;auto v=score(next);
            if(v<best){keep=next;best=v;}
            int old=8*now.first+now.second,fresh=8*v.first+v.second;
            if(fresh<=old || (rng()%18==0 && fresh-old<120)){cur.swap(next);now=v;}
        }
        std::cout<<"{\"mismatch\":"<<best.first<<",\"length\":"<<best.second<<",\"evaluated\":"<<tried;
        if(!best.first)std::cout<<",\"factors\":"<<json_array(keep);
        std::cout<<"}"<<std::endl;
    }
};
int main(int argc,char** argv){if(argc!=2)return 1;string line;while(std::getline(std::cin,line)){
    std::istringstream in(line);string mode,signs,s;int first;in>>mode>>first>>signs;Words w;while(in>>s)w.push_back(s);
    Hurwitz h;h.build(mode,first,signs);if(h.types.size()!=w.size())return 1;h.search(w,std::stoi(argv[1]));
}}
