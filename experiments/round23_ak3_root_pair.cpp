// One arm leaves the root core, and the other leaves a marked circle. Require both languages.
#define root_pair_dispatch
#include "round23_ak3_restart.cpp"
struct Two:Restart{
 unsigned test(vector<Arm> const& ar,unsigned flags){
    vector<int> degree(first.size());for(auto& a:ar){++degree[comp[a.a]];++degree[comp[a.b]];}
    int root=comp[ar[0].a]==0?0:1,sat=1-root;
    if(comp[ar[root].a]!=0 || degree[0]!=1)throw runtime_error("root is not a pendant source");
    auto& ra=ar[root];auto& sa=ar[sat];Chart plain;plain.g=base;plain.ids=n;unsigned total=0;
    auto L=choices(sa,degree);if(L[0].dir<0)throw runtime_error("orientation");
    for(auto& [orig,alts]:filter[{ra.a,ra.l}]){
        vector<pair<vector<int>,bool>> opts{{orig,false}};
        if(!orig.empty())opts.push_back({orig,true});
        else for(int u=0;u<n;++u)if(comp[u]==0 && u!=ra.a && !base[u].next[letter(ra.l[0])].empty())opts.push_back({{u},true});
        for(auto& [v,reset]:opts){
            Chart remote=plain;if(!rooted(remote,ra,root+1,v,reset))continue;
            if(!reset)remote.forbidOverlap|=1u<<root;
            map<vector<int>,vector<Alt>> groups;
            for(auto [k,a]:alts)if((flags&~total)>>k&1)groups[cohort(original[k][a],sa.a)].emplace_back(k,a);
            for(auto& [co,rows]:groups){
                NFA lang;bool restrict=!co.empty() && starts_language(remote,co,sa.l,-100,lang);
                for(auto f:L){
                    NFA joint;int start=0;vector<int> states;Chart act=remote;
                    if(restrict){
                        joint=lang;
                        if(f.start==-1)act.forbidOverlap|=1u<<sat;
                        if(f.start>=0){
                            auto [local,ok]=machine(f);auto prod=[&](){
                                vector<Pair> todo{{0,f.start}};map<Pair,int> ids{{todo[0],0}};NFA t(1);
                                for(size_t i=0;i<todo.size();++i){auto [u,v]=todo[i];
                                    for(int c=0;c<4;++c)for(int a:lang[u][c])for(int b:local[v][c]){
                                        Pair p={a,b};auto [it,fresh]=ids.emplace(p,todo.size());
                                        if(fresh){todo.push_back(p);t.emplace_back();}t[i][c].push_back(it->second);}
                                    if(todo.size()>1600)return;
                                }joint.swap(t);
                            };prod();
                        }
                        states.resize(joint.size());iota(states.begin(),states.end(),0);
                        if(!intersect(act,sa,sat+1,1,joint,0,states))continue;
                        if(act.g.size()>900){act=remote;if(!extend(act,sa,sat+1,f))continue;}
                    }else if(!extend(act,sa,sat+1,f))continue;
                    vector<int> memo(queries.size(),-1);
                    for(auto [k,a]:rows)if((flags&~total)>>k&1){
                        bool ok=true;for(int q:trials[k][a]){if(memo[q]<0)memo[q]=act.reaches(queries[q]);if(!memo[q]){ok=false;break;}}
                        if(ok)total|=1u<<k;
                    }
                    if(total==flags)return total;
                }
            }
        }
    }return total;
 }
};
int main(int argc,char**argv){
 if(argc!=5)return 2;Two s;s.cap=stoi(argv[2]);s.bound=stoi(argv[3]);s.read();s.prepare();s.load(argv[4]);
 ifstream f(argv[1]);string row;while(getline(f,row)){istringstream z(row);unsigned flags;vector<Arm> ar;Arm a;
 z>>flags;while(z>>a.a>>a.b>>a.l>>a.r)ar.push_back(a);cout<<s.test(ar,flags)<<row.substr(row.find(' '))<<endl;}
}
