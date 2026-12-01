// Independent explicit formal balls, rather than querying a backwards edge at radius five.
#define AC_R22_AUDIT_LIBRARY
#include "round22_stable_disproof_check_nine.cpp"
template<size_t N>using Tuple=std::array<Id,N>;
template<size_t N>using Set=std::unordered_set<Tuple<N>,Hash>;
template<size_t N>Tuple<N> sorted(Tuple<N> t){std::sort(t.begin(),t.end());return t;}
class Local{
    Words g;
    Id zero=g.intern(""),a=g.intern("a"),b=g.intern("b"),c=g.intern("c");
    std::map<std::pair<Id,Id>,std::vector<Id>> cache;
    template<size_t N,class F>void moves(Tuple<N> t,F emit){
        for(size_t i=0;i<N;i++){
            auto put=[&](Id v){auto q=t;q[i]=v;emit(sorted(q));};
            put(g.inv(t[i]));for(int j=0;j<4;j++)put(g.conj(t[i],j));
            for(size_t j=0;j<N;j++)if(i!=j){put(g.mul(t[i],t[j]));put(g.mul(t[i],g.inv(t[j])));}
        }
    }
    const std::vector<Id>& rewrites(Id u,Id r){
        auto [it,fresh]=cache.try_emplace({u,r});if(!fresh)return it->second;
        std::set<Id> reached{u};
        for(int k=0;k<2;k++){
            auto next=reached;
            for(Id w:reached)for(auto rel:{g.str(r),inverse(g.str(r))})for(size_t j=0;j<rel.size();j++){
                std::rotate(rel.begin(),rel.begin()+1,rel.end());
                for(size_t n=(rel.size()+1)/2;n<rel.size();n++){
                    auto h=rel.substr(0,n),tail=inverse(rel.substr(n));auto s=g.str(w);
                    for(size_t pos=s.find(h);pos!=s.npos;pos=s.find(h,pos+1))
                        next.insert(g.intern(reduce(s.substr(0,pos)+tail+s.substr(pos+n))));
                }
            }
            reached.swap(next);
        }
        it->second.assign(reached.begin(),reached.end());return it->second;
    }
public:
    void run(std::string file){
        Set<3> ball4{sorted<3>({a,b,c})},front=ball4;
        Set<3> ball5;
        for(int n=1;n<=5;n++){
            Set<3> next;
            for(auto p:front)moves(p,[&](Triple v){if(!ball4.count(v))next.insert(v);});
            if(n<5)ball4.insert(next.begin(),next.end());else ball5=std::move(next);
            front.swap(next);
        }
        Set<4> layer;
        for(Id d:{a,g.inv(a)})layer.insert(sorted<4>({a,b,c,d}));
        for(int n=0;n<3;n++){
            Set<4> next;for(auto p:layer)moves(p,[&](Tuple<4> v){if(std::find(v.begin(),v.end(),zero)==v.end())next.insert(v);});layer.swap(next);
        }
        Set<5> cases;
        for(auto p:layer)for(int i=0;i<4;i++)for(int j=0;j<4;j++)if(i!=j)for(Id d:{p[j],g.inv(p[j])}){
            Tuple<5> q{p[i],d,0,0,0};int k=2;for(int h=0;h<4;h++)if(i!=h)q[k++]=p[h];cases.insert(q);
        }
        Set<5> expected;
        std::ifstream in(file);if(!in)throw std::runtime_error("missing template residuals");
        std::string r,removed,donor,x,y,z;
        while(in>>r>>removed>>donor>>x>>y>>z){
            auto q=sorted<3>({g.intern(x),g.intern(y),g.intern(z)});expected.insert({g.intern(removed),g.intern(donor),q[0],q[1],q[2]});
        }
        std::array<size_t,6> counts{};
        for(auto q:cases){
            Triple target{q[2],q[3],q[4]},sub=target;
            if(ball4.count(target)){counts[0]++;continue;}
            auto i=std::find(sub.begin(),sub.end(),q[1]);
            if(i!=sub.end())*i=q[0];else{
                i=std::find(sub.begin(),sub.end(),g.inv(q[1]));
                if(i==sub.end())throw std::runtime_error("missing donor");
                *i=g.inv(q[0]);
            }
            sub=sorted(sub);
            if(ball4.count(sub)){counts[1]++;continue;}
            Id rel=g.intern(cyclic(g.str(q[0])+inverse(g.str(q[1]))));
            bool ok4=false,ok5=false;
            for(Id u:rewrites(q[2],rel))for(Id v:rewrites(q[3],rel))for(Id w:rewrites(q[4],rel)){
                auto t=sorted<3>({u,v,w});ok4|=bool(ball4.count(t));ok5|=bool(ball5.count(t));
            }
            if(ok4)counts[2]++;else if(ball5.count(target)||ball5.count(sub))counts[3]++;
            else if(ok5)counts[4]++;else{
                counts[5]++;if(!expected.erase(q))throw std::runtime_error("unsaved residual");
            }
        }
        if(!expected.empty())throw std::runtime_error("extra residual");
        std::cout<<"{\"cases\":"<<cases.size()<<",\"ball4\":"<<ball4.size()<<",\"bins\":[";
        for(int i=0;i<6;i++){if(i)std::cout<<",";std::cout<<counts[i];}std::cout<<"]}\n";
    }
};
int main(int argc,char** argv){if(argc!=2)return 1;Local{}.run(argv[1]);}
