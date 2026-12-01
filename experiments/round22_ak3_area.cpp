// Bounded numbers of faces of two types; the moving boundary is always distinguished.
#define AC_ROUND19_THREE_PRODUCTS_LIBRARY
#include "round19_ak3_three_products.cpp"
#include <sstream>
#include "round22_ak3_three_faces.cpp"
#include "round22_ak3_metric_lookup.cpp"
using Budget=std::array<int,2>;
struct Area {
    Metric22 metric;
    bool outer=std::getenv("AK_OUTER")!=nullptr;
    bool tracing=std::getenv("AK_AREA_PROOF")!=nullptr;
    struct Record{char tag='B';int p=0,d=0,a=0,b=0;};
    using Key=std::tuple<string,int,int>;
    std::map<Key,Record> path;
    std::unique_ptr<ThreeFaces> third;
    using Vec=std::pair<int,int>;
    std::array<string,4> rel;
    std::array<std::array<int,128>,4> occurrences{};
    int ax,ay,bx,by,det;
    std::map<std::pair<int,int>,std::set<string>> outputs;
    struct SmallMenu{std::unordered_set<string> raw;};
    std::array<std::array<SmallMenu,4>,4> smallmenu;
    std::array<string,4> doubled_rel;
    static std::string_view trim(std::string_view s){
        while(s.size()>1 && s.front()==invert(s.back())){s.remove_prefix(1);s.remove_suffix(1);}return s;
    }
    bool tiny(std::string_view w,int a,int b,Budget n){
        w=trim(w);if(w.empty())return !n[0] && !n[1];
        if(!a && !b)return false;
        int j[2],k=0;
        for(int i=0;i<2;++i){int amt=i?b:a;
            for(int t=0;t<(amt+n[i])/2;++t)j[k++]=2*i;
            for(int t=0;t<(amt-n[i])/2;++t)j[k++]=2*i+1;
        }
        if(k==1)return w.size()==rel[j[0]^1].size() && doubled_rel[j[0]^1].find(w)<w.size();
        if(k!=2)return false;
        const auto& u=rel[j[0]];const auto& v=rel[j[1]];
        if(w.size()>u.size()+v.size()){
            // Without the bridge read cyclically, the two cuffs occur as complete blocks.
            if((w.size()-u.size()-v.size())%2)return false;
            string key(w);int tag=4*j[0]+j[1];auto it=barbell.find(key);
            if(it!=barbell.end() && (it->second.first&(1u<<tag)))return bool(it->second.second&(1u<<tag));
            bool hit=bool(positive_bridge(u,v,inverse(w)));
            if(barbell.size()<250000 || it!=barbell.end()){auto& z=barbell[key];z.first|=1u<<tag;if(hit)z.second|=1u<<tag;}
            return hit;
        }
        return smallmenu[j[0]][j[1]].raw.count(string(w));
    }
    std::unordered_map<string,std::pair<uint16_t,uint16_t>> barbell;
    size_t memo_limit=std::getenv("AK_DISK_CACHE")?std::stoull(std::getenv("AK_DISK_CACHE")):400000;
    uint64_t joins=0,splits=0,visits=0;
    std::unordered_map<string,std::pair<std::vector<Budget>,std::vector<Budget>>> memo;
    Area(string a,string b):metric(a,b){
        rel={canonical(a),canonical(inverse(a)),canonical(b),canonical(inverse(b))};
        for(int i=0;i<4;++i){doubled_rel[i]=rel[i]+rel[i];
            for(int j=i;j<4;++j)for(auto& [z,_]:zero_bridge(rel[i],rel[j])){
                auto t=inverse(z);for(size_t k=0;k<t.size();++k)smallmenu[i][j].raw.insert(rotate(t,k));
            }
        }
        if(std::getenv("AK_THREE_FACES"))third=std::make_unique<ThreeFaces>(rel);
        std::tie(ax,ay)=vector(a);std::tie(bx,by)=vector(b);det=ax*by-ay*bx;
        for(int t=0;t<4;++t)for(char c:rel[t])++occurrences[t][int(c)];
    }
    Budget net(int x,int y)const{return {(-x*by+y*bx)*det,(-ax*y+ay*x)*det};}
    static string cyclic(string w){
        size_t a=0,b=w.size();while(a+1<b && w[a]==invert(w[b-1])){++a;--b;}
        auto t=w.substr(a,b-a);return std::min(canonical(t),canonical(inverse(t)));
    }
    bool solve(string w,int a,int b){
        ++visits;w=cyclic(w);if(w.empty())return true;
        auto [x,y]=vector(w);auto n=net(x,y);
        if(std::abs(n[0])>a || std::abs(n[1])>b || ((a+n[0])&1) || ((b+n[1])&1))return false;
        if(auto it=memo.find(w);it!=memo.end()){
            for(auto v:it->second.first)if(v[0]<=a && v[1]<=b){
                if(tracing && (v[0]!=a || v[1]!=b))path.try_emplace({w,a,b},Record{'P',0,0,v[0],v[1]});
                return true;
            }
            for(auto v:it->second.second)if(v[0]>=a && v[1]>=b)return false;
        }
        if(!metric.permits(w,a,b))return false;
        std::array<int,4> count{(a+n[0])/2,(a-n[0])/2,(b+n[1])/2,(b-n[1])/2};
        bool yes=step(w,n,count,a,b);
        if(memo.size()<memo_limit || memo.count(w)){
            auto& data=memo[w];(yes?data.first:data.second).push_back({a,b});
        }return yes;
    }
    bool step(const string& w,Budget n,std::array<int,4> count,int a,int b){
        if(a+b==3 && third && !tracing){
            std::array<int,3> cells;int pos=0;for(int k=0;k<4;++k)for(int j=0;j<count[k];++j)cells[pos++]=k;
            return third->solve(w,cells);
        }
        if(a+b<=2){
            return tiny(w,a,b,n);
        }
        for(int t=0;t<4;++t)if(count[t] && rel[t^1]==w)return true;
        const int l=w.size();auto ww=w+w;
        std::array<int,128> ext{},forced{};
        for(int c:string("xyXY"))for(int t=0;t<4;++t)ext[c]+=count[t]*occurrences[t][int(invert(c))];
        struct Cut{int p,d,a,b;};
        std::vector<Cut> choice;int pos=0,best=999999;
        std::array<std::vector<std::vector<Cut>>,128> by;
        std::vector<std::vector<Cut>> costcuts(outer?l:0);
        for(int p=0;p<l;++p){
            std::vector<Cut> opts;int x=0,y=0;
            for(int d=1;d<l;++d){
                char c=ww[p+d];if(c==invert(w[p])){
                    auto left=net(x,y);int loA=std::abs(left[0]),loB=std::abs(left[1]);
                    int hiA=a-std::abs(n[0]-left[0]),hiB=b-std::abs(n[1]-left[1]);
                    for(int aa=loA;aa<=hiA;aa+=2)for(int bb=loB;bb<=hiB;bb+=2){
                        if(!aa&&!bb)continue;if(aa==a && bb==b)continue;
                        if(aa+bb<=2 && !tiny(std::string_view(ww).substr(p+1,d-1),aa,bb,left))continue;
                        if(a+b-aa-bb<=2 && !tiny(std::string_view(ww).substr((p+d+1)%l,l-d-1),a-aa,b-bb,{n[0]-left[0],n[1]-left[1]}))continue;
                        if(!metric.permits(std::string_view(ww).substr(p+1,d-1),aa,bb)
                           || !metric.permits(std::string_view(ww).substr((p+d+1)%l,l-d-1),a-aa,b-bb))continue;
                        opts.push_back({p,d,aa,bb});
                    }
                }
                x+=(c=='x')-(c=='X');y+=(c=='y')-(c=='Y');
            }
            char c=w[p];if(opts.empty() && ++forced[c]>ext[c])return false;
            int cross=0;for(int t=0;t<4;++t)if(count[t])cross+=occurrences[t][int(invert(c))];
            if(cross+int(opts.size())<best){pos=p;best=cross+opts.size();choice=opts;}
            if(outer)for(auto z:opts)if(z.p+z.d<l)costcuts[p].push_back(z);
            by[c].push_back(std::move(opts));
        }
        if(outer){
            // With the gap before site zero exterior, take the maximal returning
            // intervals. They are disjoint. Their disks consume disjoint faces.
            // Every remaining site must be paired to a site on one of the other faces.
            for(char ch:string("xXyY")){
                if(std::count(w.begin(),w.end(),ch)<=ext[int(ch)])continue;
                std::vector<int> dp(l+1);const char other=invert(ch);
                for(int p=l-1;p>=0;--p){
                    int cost=(w[p]==ch)+dp[p+1];
                    for(auto z:costcuts[p]){
                        int next=p+z.d+1;if(dp[next]>=cost)continue;
                        auto [xx,yy]=vector(ww.substr(p+1,z.d-1));auto q=net(xx,yy);
                        int use=(z.a+q[0])/2*occurrences[0][int(other)]+(z.a-q[0])/2*occurrences[1][int(other)]
                               +(z.b+q[1])/2*occurrences[2][int(other)]+(z.b-q[1])/2*occurrences[3][int(other)];
                        cost=std::min(cost,use+dp[next]);
                    }dp[p]=cost;
                }if(dp[0]>ext[int(ch)])return false;
            }
        }
        bool only=false;
        for(char c:string("xXyY")){
            auto& xs=by[c];int need=ext[c]+1;if(need>int(xs.size()))continue;
            std::sort(xs.begin(),xs.end(),[](auto& u,auto& v){return u.size()<v.size();});
            int cost=0;for(int j=0;j<need;++j)cost+=xs[j].size();
            if(cost<=best*3){only=true;best=(cost+2)/3;choice.clear();for(int j=0;j<need;++j)choice.insert(choice.end(),xs[j].begin(),xs[j].end());}
        }
        for(auto c:choice){
            ++splits;auto u=ww.substr(c.p+1,c.d-1),v=ww.substr((c.p+c.d+1)%l,l-c.d-1);
            auto original=c;
            if(c.a+c.b>a+b-c.a-c.b){std::swap(u,v);c.a=a-c.a;c.b=b-c.b;}
            if(solve(u,c.a,c.b)&&solve(v,a-c.a,b-c.b)){
                if(tracing)path[{w,a,b}]={'S',original.p,original.d,original.a,original.b};return true;
            }
        }
        if(only)return false;
        std::set<std::pair<string,int>> seen;std::vector<std::pair<string,int>> children;
        auto u=rotate(w,(pos+1)%l);
        for(int t=0;t<4;++t)if(count[t])for(size_t q=0;q<rel[t].size();++q)if(rel[t][q]==invert(w[pos])){
            auto v=cyclic(product(u,rotate(rel[t],q)));
            if(seen.emplace(v,t/2).second)children.emplace_back(v,t/2);
        }
        std::sort(children.begin(),children.end(),[](auto& x,auto& y){return x.first.size()<y.first.size();});
        for(auto& [v,j]:children){++joins;if(solve(v,a-(j==0),b-(j==1))){
            if(tracing){
                bool found=false;
                for(int t=2*j;t<=2*j+1 && !found;++t)if(count[t])for(size_t q=0;q<rel[t].size();++q)
                    if(rel[t][q]==invert(w[pos]) && v==cyclic(product(u,rotate(rel[t],q)))){
                        path[{w,a,b}]={'J',pos,int(q),t,0};found=true;break;
                    }
                if(!found)throw std::logic_error("missing join");
            }return true;
        }}
        return false;
    }
    string trace(string raw,int a,int b){
        string w=cyclic(raw);auto it=path.find({w,a,b});Record z=it==path.end()?Record{}:it->second;
        string out="[\""+string(1,z.tag)+"\",\""+w+"\","+std::to_string(a)+","+std::to_string(b);
        if(z.tag=='P')out+=","+trace(w,z.a,z.b);
        if(z.tag=='J'){
            string u=rotate(w,(z.p+1)%w.size());auto child=product(u,rotate(rel[z.a],z.d));
            out+=","+std::to_string(z.p)+","+std::to_string(z.a)+","+std::to_string(z.d)+","+trace(child,a-(z.a/2==0),b-(z.a/2==1));
        }
        if(z.tag=='S'){
            string ww=rotate(w,z.p);
            out+=","+std::to_string(z.p)+","+std::to_string(z.d)+","+trace(ww.substr(1,z.d-1),z.a,z.b)+","+trace(ww.substr(z.d+1),a-z.a,b-z.b);
        }
        return out+"]";
    }

};
int main(){string a,b,w,last_a,last_b;int n,m;std::unique_ptr<Area> area;
    while(std::cin>>a>>b>>w>>n>>m){
        if(a!=last_a || b!=last_b){area=std::make_unique<Area>(a,b);last_a=a;last_b=b;}
        area->joins=area->splits=area->visits=0;
        bool v=area->solve(w,n,m);std::cout<<v<<' '<<area->joins<<' '<<area->splits<<' '<<area->visits;if(v && area->tracing)std::cout<<' '<<area->trace(w,n,m);std::cout<<std::endl;
    }
}
