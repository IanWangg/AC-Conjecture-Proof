// Independent join-only decision with original cuff-site provenance.
#define AC_ROUND19_THREE_PRODUCTS_LIBRARY
#include "round19_ak3_three_products.cpp"
#include <sstream>
using Sites=std::vector<int>;
using Marked=std::vector<Sites>;
struct Colour {
    string letter;std::vector<std::vector<bool>> mates;
    std::unordered_set<string> dead;
    uint64_t joins=0;
    string read(const Sites& v)const{string w;for(int s:v)w+=letter[s];return w;}
    Marked init(Words ws,std::istream& in){
        for(auto& w:ws)w=canonical(w);
        auto classes=ws;
        std::sort(classes.begin(),classes.end(),[](auto& a,auto& b){return a.size()==b.size()?a<b:a.size()<b.size();});
        classes.erase(std::unique(classes.begin(),classes.end()),classes.end());
        std::map<string,Sites> ids;
        std::vector<std::tuple<string,size_t,bool>> align;
        for(const auto& w:classes){
            const string opp=canonical(inverse(w)),base=std::min(opp,w);
            bool reversed=w!=base;
            size_t off=reversed?(base+base).find(inverse(w)):0;
            for(size_t j=0;j<w.size();++j){
                ids[w].push_back(letter.size());letter+=w[j];
                align.emplace_back(base,reversed?(off+w.size()-1-j)%w.size():j,reversed);
            }
        }
        mates.assign(letter.size(),std::vector<bool>(letter.size()));
        for(size_t i=0;i<letter.size();++i)for(size_t j=0;j<letter.size();++j){
            auto [a,p,f]=align[i];auto [b,q,h]=align[j];
            mates[i][j]=letter[i]==invert(letter[j]) && !(a==b && p==q && f!=h);
        }
        unsigned count;in>>count;
        for(unsigned k=0;k<count;++k){size_t i,j;in>>i>>j;mates.at(i).at(j)=mates.at(j).at(i)=false;}
        Marked out;for(auto& w:ws)out.push_back(ids[w]);return out;
    }
    bool shorten(Sites& w){
        Sites s;
        for(int i:w){if(!s.empty() && letter[i]==invert(letter[s.back()])){if(!mates[i][s.back()])return false;s.pop_back();}else s.push_back(i);}
        size_t a=0,b=s.size();while(a+1<b && letter[s[a]]==invert(letter[s[b-1]])){
            if(!mates[s[a]][s[b-1]])return false;
            ++a;--b;
        }
        w.assign(s.begin()+a,s.begin()+b);
        if(w.size()>1){
            size_t best=0;
            for(size_t i=1;i<w.size();++i)for(size_t j=0;j<w.size();++j){
                int d=w[(i+j)%w.size()]-w[(best+j)%w.size()];
                if(d){if(d<0)best=i;break;}
            }
            std::rotate(w.begin(),w.begin()+best,w.end());
        }
        return true;
    }
    bool solve(Marked h){
        if(h.size()<=3){Words ws;for(auto& w:h)ws.push_back(read(w));Counters c;return !Equation(c).solve(ws).empty();}
        std::sort(h.begin(),h.end());string key;
        for(auto& w:h){for(int a:w)key+=char(a+1);key+=char(0);}
        if(dead.count(key))return false;
        bool hit=branch(h);
        if(!hit && dead.size()<300000)dead.insert(key);
        return hit;
    }
    bool branch(const Marked& h){
        std::vector<int> count(letter.size());
        for(auto& w:h)for(int a:w)++count[a];
        std::vector<int> capacity(letter.size());
        for(size_t i=0;i<count.size();++i){
            for(size_t j=0;j<count.size();++j)if(mates[i][j])capacity[i]+=count[j];
            if(capacity[i]<count[i])return false;
        }
        size_t r=0,site=0;int best=1<<28;bool forced=false;
        for(size_t i=0;i<h.size();++i){
            if(i && h[i-1]==h[i])continue;
            const auto& w=h[i];
            std::set<std::pair<int,int>> sums{{0,0}};
            for(size_t j=0;j<h.size();++j)if(j!=i){
                auto [a,b]=vector(read(h[j]));auto add=sums;
                for(auto [x,y]:sums)add.emplace(a+x,b+y);
                sums.swap(add);
            }
            auto cap=capacity;std::vector<int> need(letter.size());
            for(size_t j=0;j<cap.size();++j)for(int a:w)if(mates[j][a])--cap[j];
            int entire=0;
            for(size_t p=0;p<w.size();++p){
                int a=w[p],x=0,y=0;bool self=false;entire+=cap[a];
                for(size_t q=1;q<w.size();++q){
                    int b=w[(p+q)%w.size()];char c=letter[b];
                    if(mates[a][b] && sums.count({-x,-y})){self=true;break;}
                    x+=(c=='x')-(c=='X');y+=(c=='y')-(c=='Y');
                }
                if(self)continue;
                if(++need[a]>cap[a])return false;
                if(cap[a]<best){r=i;site=p;best=cap[a];forced=true;}
            }
            if(!forced && best>entire){r=i;best=entire;}
        }
        const auto& w=h[r];std::set<Marked> seen;
        for(size_t p=0;p<w.size();++p)if(!forced || p==site)for(size_t j=0;j<h.size();++j)if(j!=r){
            auto& v=h[j];
            for(size_t q=0;q<v.size();++q)if(mates[w[p]][v[q]]){
                Sites s;for(size_t d=1;d<w.size();++d)s.push_back(w[(p+d)%w.size()]);
                for(size_t d=1;d<v.size();++d)s.push_back(v[(q+d)%v.size()]);
                ++joins;if(!shorten(s))continue;
                Marked next;for(size_t k=0;k<h.size();++k)if(k!=r && k!=j)next.push_back(h[k]);
                if(!s.empty())next.push_back(s);std::sort(next.begin(),next.end());
                if(seen.insert(next).second && solve(next))return true;
            }
        }
        return false;
    }
};
int main(){string line;while(std::getline(std::cin,line)){
    std::istringstream in(line);int n;in>>n;Words w(n);for(auto& s:w)in>>s;
    Colour c;auto h=c.init(w,in);if(c.letter.size()>=255)return 2;
    auto hit=c.solve(h);std::cout<<hit<<' '<<c.joins<<" 0"<<std::endl;
}}
