// Exact coefficient and dependency-vector corridor for an isolated width-nine interval.
#define AC_ROUND06_INSTRUCTION_DISTANCE_LIBRARY
#include "round06_free_instruction_distance.cpp"
#include <set>
#include <map>
#include <fstream>
#include <numeric>
using namespace free_distance;
using Six=std::array<int,6>;
struct Op{int r,j,k;}; // j=-2 inverse, -1 conjugate, >=0 signed right product.
std::vector<Op> menu(){
    std::vector<Op> ops;
    for(int i=0;i<3;i++){
        ops.push_back({i,-2,0});
        for(int k=0;k<4;k++)ops.push_back({i,-1,k});
        for(int j=0;j<3;j++)if(j!=i)for(int sign:{-1,1})ops.push_back({i,j,sign});
    }
    return ops;
}
bool sliding(Op op,int spare,int donor){int other=3-spare-donor;
    return (op.r==other && op.j!=spare)||(op.r==donor && op.j==-2);
}
Six apply(Six s,Op op){
    int r=op.r,j=op.j;
    if(j==-2){s[r]*=-1;s[3+r]*=-1;}
    else if(j>=0){s[r]+=op.k*s[j];s[3+j]-=op.k*s[3+r];}
    return s;
}
class Search{
    using T=State<3>;using P=State<2>;
    using Set=std::unordered_set<P,StateHash<2>>;
    WordTable g;
    Id a=g.intern("a"),b=g.intern("b"),one=g.intern("");
    std::vector<Op> ops=menu();
    Set ordinary;
    std::unordered_map<P,bool,StateHash<2>> seen;
    std::array<std::set<Six>,9> allowed;
    std::array<std::map<Six,std::vector<std::pair<Op,Six>>>,9> routes;
    std::array<uint64_t,9> counts{};
    uint64_t terminals=0,covered=0;
    using Case=State<4>;
    std::unordered_set<Case,StateHash<4>> residual;
    P pair(Id a,Id b){return a<b?P{a,b}:P{b,a};}
    bool near(P p){
        if(ordinary.count(p))return true;
        auto it=seen.find(p);if(it!=seen.end())return it->second;
        auto one_back=[&](P t){return visit_neighbors(g,t,false,[&](P q){return ordinary.count(pair(q[0],q[1]))>0;});};
        bool ok=one_back(p);
        return seen[p]=ok;
    }
    bool lift=false;
    int birth_sign=1;
    std::array<Op,8> trace{};
    int internal=7;
    static bool commute(Op a,Op b){return a.r!=b.r && a.j!=b.r && b.j!=a.r;}
    bool canonical(Op op,int depth){
        if(internal==7)return true;
        for(int j=depth-1;j>=0;j--){
            Op prior=trace[j];
            if(!commute(prior,op)){
                bool inverse=prior.r==op.r && prior.j==op.j &&
                    (op.j==-2 || (op.j==-1 && (op.k^1)==prior.k) || (op.j>=0 && op.k==-prior.k));
                return !inverse;
            }
            if(prior.r>op.r)return false;
        }
        return !sliding(op,2,0);
    }
    bool can_slide_at_end(int killed,int donor){
        for(int i=0;i<internal;i++)if(sliding(trace[i],killed,donor)){
            bool free=true;
            for(int j=i+1;j<internal;j++)if(!commute(trace[i],trace[j])){free=false;break;}
            if(free)return true;
        }
        return false;
    }
    std::unordered_set<Case,StateHash<4>> requested;
    std::set<std::vector<std::string>> systems;
    uint64_t lifted=0;
    std::string cyclic(Id w){
        std::string r=g.at(w);
        while(r.size()>1&&r.front()==inverse_letter(r.back()))r=r.substr(1,r.size()-2);
        std::string best=r;
        for(auto s:{r,g.at(g.inverse(g.intern(r)))})for(size_t i=0;i<s.size();i++)best=std::min(best,s.substr(i)+s.substr(0,i));
        return best;
    }
    bool possible(const std::string& r){
        if(r.empty())return true;
        if(r.find_first_of("abAB")==std::string::npos||r.find_first_of("xyXY")==std::string::npos)return false;
        int a=0,b=0,x=0,y=0;
        for(char c:r){a+=(c=='a')-(c=='A');b+=(c=='b')-(c=='B');x+=(c=='x')-(c=='X');y+=(c=='y')-(c=='Y');}
        // A unimodular change of coordinates preserves the gcd of a vector.
        return std::gcd(std::abs(a),std::abs(b))==std::gcd(std::abs(x),std::abs(y));
    }
    void lift_case(T t,int killed,int donor,int polarity,Case key){
        if(!requested.count(key))return;
        lifted++;
        Id z=g.intern("z");
        T full{a,b,g.product(z,birth_sign>0?a:g.inverse(a))};
        for(int h=0;h<internal;h++){Op op=trace[h];
            Id v=full[op.r];
            if(op.j==-2)v=g.inverse(v);else if(op.j==-1)v=g.conjugate(v,op.k);
            else v=g.product(v,op.k>0?full[op.j]:g.inverse(full[op.j]));
            full[op.r]=v;
        }
        full[killed]=g.product(full[killed],polarity==1?g.inverse(full[donor]):full[donor]);
        std::string death=cyclic(g.product(key[0],g.inverse(key[1])));
        if(!possible(death))return;
        std::vector<std::vector<std::string>> clauses;
        for(int i=0;i<3;i++){
            std::map<Id,int> deriv;
            Id prefix=one;
            for(char c:g.at(full[i])){
                if(c=='z')deriv[prefix]++;
                else if(c=='Z')deriv[prefix]--;
                else prefix=g.product(prefix,g.intern(std::string(1,c)));
            }
            if(i==killed)deriv[one]--;
            for(auto [u,m]:deriv)if(m){
                std::vector<std::string> options;
                for(auto [v,n]:deriv)if(m*n<0){
                    std::string r=cyclic(g.product(u,g.inverse(v)));
                    if(possible(r))options.push_back(r);
                }
                std::sort(options.begin(),options.end());options.erase(std::unique(options.begin(),options.end()),options.end());
                if(options.empty())return;
                clauses.push_back(std::move(options));
            }
        }
        // Keep all singleton clauses and at most one disjunction. Dropping
        // a clause enlarges the candidate set.
        std::sort(clauses.begin(),clauses.end(),[](auto& l,auto& r){return l.size()!=r.size()?l.size()<r.size():l<r;});
        std::vector<std::string> required;
        if(!death.empty())required.push_back(death);
        std::vector<std::string> branch{""};
        for(auto& c:clauses)if(c.size()==1)required.push_back(c[0]);else{branch=c;break;}
        for(auto& extra:branch){
            auto rr=required;if(!extra.empty())rr.push_back(extra);
            std::sort(rr.begin(),rr.end());rr.erase(std::unique(rr.begin(),rr.end()),rr.end());
            auto x=g.at(t[donor]),y=g.at(t[3-killed-donor]);if(x>y)std::swap(x,y);
            rr.insert(rr.begin(),y);rr.insert(rr.begin(),x);
            systems.insert(std::move(rr));
        }
    }
    void last(T t,Six s,Op op){
        for(int r=0;r<3;r++)if(s[r]==1)for(int j=0;j<3;j++)if(j!=r && s[j]==0 && std::abs(s[3+j])==1){
            int h=3-r-j;
            if(s[h]!=0 || s[3+h]!=0 || s[3+r]!=1 || sliding(op,r,j)||(internal>7 && can_slide_at_end(r,j)))continue;
            // lambda_r=1 because lambda dot z-vector=1.
            auto signed_donor=s[3+j]==-1?t[j]:g.inverse(t[j]);
            P p=pair(t[j],t[h]);terminals++;
            if(lift){lift_case(t,r,j,s[3+j]==-1?1:-1,{t[r],signed_donor,p[0],p[1]});continue;}
            if(near(p)||near(pair(s[3+j]==-1?t[r]:g.inverse(t[r]),t[h])))covered++;
            else residual.insert({t[r],signed_donor,p[0],p[1]});
        }
    }
    void dfs(T t,Six s,int depth){
        counts[depth]++;
        auto& by_state=routes[depth];
        auto it=by_state.find(s);
        if(it==by_state.end()){
            auto& v=by_state[s];
            for(auto op:ops){
                Six u=apply(s,op);
                if(allowed[internal-1-depth].count(u))v.push_back({op,u});
            }
            it=by_state.find(s);
        }
        for(auto [op,u]:it->second){
            if(!canonical(op,depth))continue;
            T q=t;
            Id v=t[op.r];
            if(op.j==-2)v=g.inverse(v);
            else if(op.j==-1)v=g.conjugate(v,op.k);
            else v=g.product(v,op.k>0?t[op.j]:g.inverse(t[op.j]));
            if(v==one||v==t[op.r])continue;
            q[op.r]=v;
            trace[depth]=op;
            if(depth==internal-1)last(q,u,op);else dfs(q,u,depth+1);
        }
    }
public:
    void control(bool ten){
        internal=ten?8:7;
        lift=true;birth_sign=1;
        T t{a,b,a};Six s{0,0,1,-1,0,1};
        const std::vector<int> indices=ten?std::vector<int>{17,10,12,19,21,16,22,20}:
            std::vector<int>{19,17,3,0,4,16,20};
        for(int i=0;i<internal;i++){
            auto op=ops[indices[i]];
            if(!canonical(op,i))throw std::runtime_error("canonical control rejected");
            trace[i]=op;s=apply(s,op);Id v=t[op.r];
            if(op.j==-2)v=g.inverse(v);else if(op.j==-1)v=g.conjugate(v,op.k);
            else v=g.product(v,op.k>0?t[op.j]:g.inverse(t[op.j]));
            t[op.r]=v;
        }
        auto expected=ten?std::vector<std::string>{"a","yxbXY"}:std::vector<std::string>{"A","b"};
        auto p=pair(g.intern(expected[0]),g.intern(expected[1]));requested.insert({a,a,p[0],p[1]});
        last(t,s,trace[internal-1]);
        if(lifted!=1||systems!=std::set<std::vector<std::string>>{expected})throw std::runtime_error("lost literal control");
        std::cout<<"{\"transported_traces\":1,\"systems\":1,\"old_equations\":0}\n";
    }
    void run(int sign,int first,int radius,const char* input){
        birth_sign=sign;lift=input!=nullptr;
        if(const char* w=std::getenv("AC_INTERVAL_WIDTH"))internal=std::stoi(w)-2;
        if(internal<7||internal>8)throw std::runtime_error("width must be 9 or 10");
        if(lift){
            std::ifstream in(input);if(!in)throw std::runtime_error("missing requested templates");
            std::string u,v,x,y;
            while(in>>u>>v>>x>>y){auto p=pair(g.intern(x),g.intern(y));requested.insert({g.intern(u),g.intern(v),p[0],p[1]});}
            radius=0;
        }
        for(int r=0;r<3;r++)for(int j=0;j<3;j++)if(j!=r)for(int d:{-1,1}){
            Six s{};s[r]=1;s[3+r]=1;s[3+j]=d;allowed[0].insert(s);
        }
        for(int k=1;k<internal;k++)for(auto s:allowed[k-1])for(auto op:ops)allowed[k].insert(apply(s,op));
        Set front{pair(a,b)};ordinary=front;
        for(int k=0;k<radius;k++){
            Set next;for(auto p:front)visit_neighbors(g,p,false,[&](P q){q=pair(q[0],q[1]);if(ordinary.insert(q).second)next.insert(q);return false;});front.swap(next);
        }
        Six s{0,0,1,-sign,0,1};
        T t{a,b,sign>0?a:g.inverse(a)};
        Op op=ops.at(first);trace[0]=op;
        if(!sliding(op,2,0)){
            Id v=t[op.r];
            if(op.j==-2)v=g.inverse(v);else if(op.j==-1)v=g.conjugate(v,op.k);
            else v=g.product(v,op.k>0?t[op.j]:g.inverse(t[op.j]));
            if(v!=one&&v!=t[op.r]){
                t[op.r]=v;s=apply(s,op);if(allowed[internal-1].count(s))dfs(t,s,1);
            }
        }
        if(lift){
            for(auto& sys:systems){for(size_t k=0;k<sys.size();k++){if(k)std::cout<<" ";std::cout<<sys[k];}std::cout<<"\n";}
            std::cerr<<"lifted "<<lifted<<" systems "<<systems.size()<<"\n";
        }
        for(auto c:residual)std::cout<<g.at(c[0])<<" "<<g.at(c[1])<<" "<<g.at(c[2])<<" "<<g.at(c[3])<<"\n";
        std::cerr<<"counts "<<terminals<<" "<<covered<<" "<<residual.size()<<" "<<g.size()<<"\n";
    }
};
int main(int argc,char** argv){if(argc==2&&(std::string(argv[1])=="--control"||std::string(argv[1])=="--control-10")){Search{}.control(std::string(argv[1])=="--control-10");return 0;}if(argc!=4&&argc!=5)return 1;Search{}.run(std::stoi(argv[1]),std::stoi(argv[2]),std::stoi(argv[3]),argc==5?argv[4]:nullptr);}
