// Independent width-nine audit with full mod-three exponent matrices,
// explicit radius-seven membership, and the Fox product rule.
#include <algorithm>
#include <array>
#include <cctype>
#include <cstdint>
#include <deque>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <sstream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using Id=uint32_t;
using Triple=std::array<Id,3>;
using Case=std::array<Id,4>;
using M=std::array<int,9>;
constexpr Id none=UINT32_MAX;
struct Hash{template<class T>size_t operator()(const T& a)const{size_t h=0;for(auto v:a)h=(h*1000000007)^v;return h;}};
char flip(char c){return std::islower(c)?std::toupper(c):std::tolower(c);}
std::string inverse(std::string s){std::reverse(s.begin(),s.end());for(char& c:s)c=flip(c);return s;}
std::string reduce(std::string s){
    std::string w;for(char c:s){if(!w.empty()&&w.back()==flip(c))w.pop_back();else w+=c;}return w;
}
std::string cyclic(std::string s){
    s=reduce(s);while(s.size()>1&&s.front()==flip(s.back()))s=s.substr(1,s.size()-2);
    std::string best=s;
    for(auto w:{s,inverse(s)})for(size_t i=0;i<w.size();i++){std::rotate(w.begin(),w.begin()+1,w.end());best=std::min(best,w);}
    return best;
}
bool possible(const std::string& w){
    if(w.empty())return true;
    if(w.find_first_of("abAB")==w.npos||w.find_first_of("xyXY")==w.npos)return false;
    std::array<int,4> ex{};for(char c:w)ex[std::string("abxy").find(std::tolower(c))]+=std::islower(c)?1:-1;
    return std::gcd(ex[0],ex[1])==std::gcd(ex[2],ex[3]);
}
class Words{
    struct Row{const std::string* w;Id inverse=none;std::array<Id,4> conjugates{none,none,none,none};int a,b;};
    std::unordered_map<std::string,Id> ids;
    std::vector<Row> rows;
    struct Entry{uint64_t key=UINT64_MAX;Id v=0;};
    std::vector<Entry> memo=std::vector<Entry>(1<<19);
public:
    Id intern(const std::string& w){
        auto [it,f]=ids.try_emplace(w,ids.size());
        if(f){
            Row r{};r.w=&it->first;r.a=r.b=0;
            for(char c:w){r.a+=(c=='a')-(c=='A');r.b+=(c=='b')-(c=='B');}
            rows.push_back(r);
        }
        return it->second;
    }
    const std::string& str(Id a)const{return *rows[a].w;}
    bool ex_equal(Id a,Id b,int sign)const{return rows[a].a==sign*rows[b].a&&rows[a].b==sign*rows[b].b;}
    Id inv(Id a){
        if(rows[a].inverse==none){Id v=intern(inverse(str(a)));rows[a].inverse=v;rows[v].inverse=a;}return rows[a].inverse;
    }
    Id mul(Id a,Id b){
        auto& e=memo[((a*0x85ebca6bU)^(b*0xc2b2ae35U))%memo.size()];
        auto k=(uint64_t(a)<<32)|b;
        if(e.key!=k){
            std::string w=str(a);for(char c:str(b)){if(!w.empty()&&w.back()==flip(c))w.pop_back();else w+=c;}
            Id v=intern(w);e={k,v};
        }
        return e.v;
    }
    Id conj(Id a,int k){
        if(rows[a].conjugates[k]==none){
            char c=std::string("xXyY")[k];Id v=intern(reduce(c+str(a)+flip(c)));rows[a].conjugates[k]=v;rows[v].conjugates[k^1]=a;
        }
        return rows[a].conjugates[k];
    }
};
struct Op{int slot,kind,arg,sign;};
using Deriv=std::map<Id,int>;
class Audit{
    Words g;
    Id one=g.intern(""),a=g.intern("a"),b=g.intern("b");
    std::vector<Op> ops;
    std::array<Op,8> trace;
    int internal=7;
    std::unordered_map<uint64_t,bool> extra;
    std::unordered_set<uint64_t> ball;
    std::unordered_set<Case,Hash> raw,marked,seen;
    std::set<std::vector<std::string>> expected,found;
    std::array<std::array<bool,19683>,9> feasible{};
    std::vector<std::array<unsigned short,27>> transitions{19683};
    int sign;
    uint64_t terminals=0,lifted=0;
    static uint64_t pair(Id x,Id y){if(x>y)std::swap(x,y);return (uint64_t(x)<<32)|y;}
    template<class F>bool pair_edges(Id u,Id v,F accept){
        for(auto p:{std::array<Id,2>{u,v},std::array<Id,2>{v,u}}){
            auto [x,y]=p;
            if(accept(g.inv(x),y)||accept(g.mul(x,y),y)||accept(g.mul(x,g.inv(y)),y))return true;
            for(int k=0;k<4;k++)if(accept(g.conj(x,k),y))return true;
        }
        return false;
    }
    Id apply(Triple t,Op o){
        if(o.kind==0)return g.inv(t[o.slot]);
        if(o.kind==1)return g.conj(t[o.slot],o.arg);
        return g.mul(t[o.slot],o.sign<0?g.inv(t[o.arg]):t[o.arg]);
    }
    static int encode(M m){int n=0;for(int v:m)n=3*n+(v+6)%3;return n;}
    void matrices(){
        for(int code=0;code<19683;code++){
            M m;int n=code;for(int k=8;k>=0;k--){m[k]=n%3;n/=3;}
            for(int r=0;r<3;r++)for(int d=0;d<3;d++)if(r!=d)for(int sg:{1,-1}){
                int o=3-r-d;
                if(m[3*r+2]==1&&m[3*d+2]==0&&m[3*o+2]==0&&
                    (m[3*r]-sg*m[3*d])%3==0&&(m[3*r+1]-sg*m[3*d+1])%3==0)feasible[0][code]=true;
            }
            for(size_t i=0;i<ops.size();i++){
                auto op=ops[i];M q=m;int r=3*op.slot;
                for(int k=0;k<3;k++){
                    if(op.kind==0)q[r+k]=-m[r+k];
                    if(op.kind==2)q[r+k]+=op.sign*m[3*op.arg+k];
                }
                transitions[code][i]=encode(q);
            }
        }
        for(int n=1;n<=internal;n++)for(int code=0;code<19683;code++)
            for(auto child:transitions[code])if(feasible[n-1][child]){feasible[n][code]=true;break;}
    }
    static bool slides(Op op,int killed,int donor){
        if(op.slot==donor)return op.kind==0;
        if(op.slot==killed)return false;
        return op.kind!=2||op.arg!=killed;
    }
    static bool independent(Op u,Op v){
        return u.slot!=v.slot && (u.kind!=2||u.arg!=v.slot) && (v.kind!=2||v.arg!=u.slot);
    }
    bool admissible(Op op,int depth){
        if(internal==7)return true;
        for(int i=depth-1;i>=0;i--){
            Op u=trace[i];
            if(independent(u,op)){if(op.slot<u.slot)return false;continue;}
            if(u.slot==op.slot && u.kind==op.kind &&
                (op.kind==0 || (op.kind==1 && (u.arg^op.arg)==1) ||
                 (op.kind==2 && u.arg==op.arg && u.sign!=op.sign)))return false;
            return true;
        }
        return !slides(op,2,0);
    }
    bool end_prune(int r,int j){
        if(internal==7)return false;
        for(int k=internal-1;k>=0;k--){
            if(!slides(trace[k],r,j))continue;
            bool movable=true;
            for(int m=k+1;m<internal;m++)movable &= independent(trace[m],trace[k]);
            if(movable)return true;
        }
        return false;
    }
    bool short_pair(Id x,Id y){
        auto k=pair(x,y);
        if(ball.count(k))return true;
        if(internal==7)return false;
        auto it=extra.find(k);if(it!=extra.end())return it->second;
        return extra[k]=pair_edges(x,y,[&](Id a,Id b){return ball.count(pair(a,b))>0;});
    }
    Deriv scale(const Deriv& d,Id word,int factor){
        Deriv out;for(auto [k,v]:d)if(v)out[g.mul(word,k)]+=factor*v;return out;
    }
    void derivative(Case key,int killed,int donor,int polarity){
        lifted++;
        Triple t{a,b,sign>0?a:g.inv(a)};
        std::array<Deriv,3> deriv;deriv[2][one]=1;
        for(int step=0;step<internal;step++){Op op=trace[step];
            int r=op.slot;
            if(op.kind==0)deriv[r]=scale(deriv[r],g.inv(t[r]),-1);
            if(op.kind==1)deriv[r]=scale(deriv[r],g.intern(std::string(1,std::string("xXyY")[op.arg])),1);
            if(op.kind==2){
                Id prefix=t[r];if(op.sign<0)prefix=g.mul(prefix,g.inv(t[op.arg]));
                for(auto [k,v]:scale(deriv[op.arg],prefix,op.sign))deriv[r][k]+=v;
            }
            t[r]=apply(t,op);
        }
        // Final product by the donor to the negative of its matching sign.
        Id prefix=t[killed];if(polarity==1)prefix=g.mul(prefix,g.inv(t[donor]));
        for(auto [k,v]:scale(deriv[donor],prefix,-polarity))deriv[killed][k]+=v;
        deriv[killed][one]--;
        std::string death=cyclic(g.str(key[0])+inverse(g.str(key[1])));
        if(!possible(death))return;
        std::set<std::string> must;if(!death.empty())must.insert(death);
        std::set<std::string> branch;
        for(auto& d:deriv)for(auto [k,v]:d)if(v){
            std::set<std::string> clause;
            for(auto [j,w]:d)if(w*v<0){auto r=cyclic(g.str(k)+inverse(g.str(j)));if(possible(r))clause.insert(r);}
            if(clause.empty())return;
            if(clause.size()==1)must.insert(*clause.begin());
            else if(branch.empty()||clause.size()<branch.size()||(clause.size()==branch.size()&&clause<branch))branch=clause;
        }
        if(branch.empty())branch.insert("");
        for(auto r:branch){
            auto set=must;if(!r.empty())set.insert(r);
            auto u=g.str(key[2]),v=g.str(key[3]);if(u>v)std::swap(u,v);
            std::vector<std::string> record{u,v};record.insert(record.end(),set.begin(),set.end());
            if(!expected.count(record))throw std::runtime_error("missing required auxiliary system");
            found.insert(record);
        }
    }
    void terminal(Triple t,std::array<int,3> z,Op last){
        for(int r=0;r<3;r++)if(z[r]==1)for(int j=0;j<3;j++)if(j!=r){
            int k=3-r-j;
            if(z[j]||z[k]||slides(last,r,j)||end_prune(r,j))continue;
            for(int sg:{-1,1})if(g.ex_equal(t[r],t[j],sg)){
                terminals++;
                if(short_pair(t[j],t[k])||short_pair(sg<0?g.inv(t[r]):t[r],t[k]))continue;
                Case key{t[r],sg<0?g.inv(t[j]):t[j],std::min(t[j],t[k]),std::max(t[j],t[k])};
                if(!raw.count(key))throw std::runtime_error("missing radius-seven exception");
                seen.insert(key);
                if(marked.count(key))derivative(key,r,j,sg);
            }
        }
    }
    void walk(Triple t,std::array<int,3> z,int code,int depth,int first){
        for(int i=0;i<27;i++){
            if(!depth&&i!=first)continue;
            auto op=ops[i];if((!depth&&slides(op,2,0))||!admissible(op,depth))continue;
            int child=transitions[code][i];
            if(!feasible[internal-1-depth][child])continue;
            auto marks=z;
            if(op.kind==0)marks[op.slot]*=-1;
            else if(op.kind==2)marks[op.slot]+=op.sign*marks[op.arg];
            Triple q=t;q[op.slot]=apply(t,op);
            if(q[op.slot]==one||q[op.slot]==t[op.slot])continue;
            trace[depth]=op;
            if(depth==internal-1)terminal(q,marks,op);else walk(q,marks,child,depth+1,first);
        }
    }
    std::unordered_set<Case,Hash> load(std::string path){
        std::ifstream in(path);if(!in)throw std::runtime_error("missing template file");
        std::unordered_set<Case,Hash> out;
        std::string a,b,c,d;while(in>>a>>b>>c>>d){
            Id u=g.intern(c),v=g.intern(d);out.insert({g.intern(a),g.intern(b),std::min(u,v),std::max(u,v)});
        }
        return out;
    }
    bool reachable(Id x,Id y,int steps){
        if(ball.count(pair(x,y)))return true;
        if(!steps)return false;
        size_t size=g.str(x).size()+g.str(y).size();
        return pair_edges(x,y,[&](Id u,Id v){return g.str(u).size()+g.str(v).size()<size&&reachable(u,v,steps-1);});
    }
    std::vector<Id> rewrite(Id x,std::string rel){
        auto w=g.str(x);std::vector<Id> options{x};
        for(auto s:{rel,inverse(rel)})for(size_t i=0;i<s.size();i++){
            std::rotate(s.begin(),s.begin()+1,s.end());
            for(size_t cut=1+rel.size()/2;cut<=s.size();cut++){
                auto part=s.substr(0,cut);
                for(size_t at=w.find(part);at!=w.npos;at=w.find(part,at+1))
                    options.push_back(g.intern(reduce(w.substr(0,at)+inverse(s.substr(cut))+w.substr(at+cut))));
            }
        }
        std::sort(options.begin(),options.end());options.erase(std::unique(options.begin(),options.end()),options.end());return options;
    }
    void validate_rules(Case q){
        auto [u,v,x,y]=q;
        auto r=cyclic(g.str(u)+inverse(g.str(v)));
        if(!possible(r))return;
        std::array<Id,2> substituted{x,y};
        bool replaced=false;
        for(auto& w:substituted)if(w==v||w==g.inv(v)){w=w==v?u:g.inv(u);replaced=true;break;}
        if(!replaced)throw std::runtime_error("no signed retained donor");
        for(auto p:{std::array<Id,2>{x,y},substituted}){
            for(auto l:rewrite(p[0],r))for(auto h:rewrite(p[1],r))if(reachable(l,h,internal-3))return;
        }
        throw std::runtime_error("unverified eleven-step coverage");
    }
public:
    void control(bool ten){
        sign=1;
        if(ten){
            internal=8;
            std::array<Op,8> steps{Op{1,2,2,1},Op{1,1,0,0},Op{1,1,2,0},Op{2,1,0,0},Op{2,1,2,0},Op{1,2,2,-1},Op{2,1,3,0},Op{2,1,1,0}};
            for(int i=0;i<8;i++){
                if(!admissible(steps[i],i))throw std::runtime_error("canonical control rejected");
                trace[i]=steps[i];
            }
            if(end_prune(2,0))throw std::runtime_error("control incorrectly slides at death");
            expected.insert({"a","yxbXY"});
            derivative({a,a,a,g.intern("yxbXY")},2,0,1);
        }else{
        trace={Op{2,1,0,0},Op{1,2,2,1},Op{0,1,2,0},Op{0,0,0,0},Op{0,1,3,0},Op{1,2,2,-1},Op{2,1,1,0},Op{}};
        expected.insert({"A","b"});
        derivative({a,a,g.inv(a),b},2,0,-1);
        }
        if(found!=expected||lifted!=1)throw std::runtime_error("Fox control failed");
        std::cout<<"{\"transported_traces\":1,\"systems\":1,\"old_equations\":0}\n";
    }
    void run(int sg,int first,std::string rawpath,std::string markedpath,std::string syspath){
        sign=sg;
        if(const char* w=std::getenv("AC_INTERVAL_WIDTH"))internal=std::stoi(w)-2;
        if(internal!=7&&internal!=8)throw std::runtime_error("bad width");
        for(int i=0;i<3;i++){
            ops.push_back({i,0,0,0});for(int k=0;k<4;k++)ops.push_back({i,1,k,0});
            for(int j=0;j<3;j++)if(j!=i)for(int s:{-1,1})ops.push_back({i,2,j,s});
        }
        matrices();
        raw=load(rawpath);marked=load(markedpath);
        std::ifstream in(syspath);if(!in)throw std::runtime_error("missing systems");
        std::string line;while(std::getline(in,line)){
            std::istringstream ss(line);std::string w;std::vector<std::string> record;while(ss>>w)record.push_back(w);
            expected.insert(record);
        }
        std::vector<uint64_t> front{pair(a,b)};ball.insert(front[0]);
        for(int depth=1;depth<=7;depth++){
            std::vector<uint64_t> next;
            for(auto k:front)pair_edges(k>>32,Id(k),[&](Id u,Id v){auto k=pair(u,v);if(ball.insert(k).second)next.push_back(k);return false;});
            front.swap(next);
        }
        front.clear();front.shrink_to_fit();
        walk({a,b,sg<0?g.inv(a):a},{0,0,1},encode({1,0,0,0,1,0,sg,0,1}),0,first);
        if(seen!=raw||expected!=found)throw std::runtime_error("set mismatch");
        for(auto q:raw)if(!marked.count(q))validate_rules(q);
        std::cout<<"{\"sign\":"<<sg<<",\"first\":"<<first<<",\"ordinary_ball\":"<<ball.size()<<",\"terminals\":"<<terminals
                 <<",\"raw\":"<<raw.size()<<",\"lifted\":"<<lifted<<",\"systems\":"<<found.size()<<"}\n";
    }
};
#ifndef AC_R22_AUDIT_LIBRARY
int main(int argc,char** argv){if(argc==2&&(std::string(argv[1])=="--control"||std::string(argv[1])=="--control-10")){Audit{}.control(std::string(argv[1])=="--control-10");return 0;}if(argc!=6)return 1;Audit{}.run(std::stoi(argv[1]),std::stoi(argv[2]),argv[3],argv[4],argv[5]);}

#endif
