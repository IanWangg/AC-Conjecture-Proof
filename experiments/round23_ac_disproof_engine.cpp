// Signed singleton-block schedules. Intern based graphs to share suffix tests.
#include <algorithm>
#include <array>
#include <deque>
#include <iostream>
#include <fstream>
#include <map>
#include <numeric>
#include <set>
#include <stdexcept>
#include <string>
#include <tuple>
#include <vector>
#include <unordered_map>
#include <unordered_set>
#include <cstdint>
using namespace std;
using Graph=vector<int>;
using Map=vector<pair<int,int>>;
const string letters="xXyY";
vector<Graph> cores;
size_t graph_bytes=0;
unordered_map<uint64_t,vector<int>> graph_buckets;
int intern(const Graph& g){
    uint64_t hash=1469598103934665603ULL;
    for(int v:g)hash=(hash^uint32_t(v+1))*1099511628211ULL;
    auto& bucket=graph_buckets[hash];
    for(int id:bucket)if(cores[id]==g)return id;
    int id=cores.size();cores.push_back(g);bucket.push_back(id);
    graph_bytes+=sizeof(int)*g.size();
    return id;
}
struct Fold {
    vector<array<int,4>> edges;
    vector<int> parent;
    vector<pair<int,int>> pending;
    int vertex(){
        int i=parent.size();
        parent.push_back(i);
        edges.push_back({-1,-1,-1,-1});
        return i;
    }
    int root(int i){
        while(parent[i]!=i){parent[i]=parent[parent[i]]; i=parent[i];}
        return i;
    }
    void attach(int i,int c,int j){
        if(edges[i][c]<0) edges[i][c]=j;
        else pending.emplace_back(edges[i][c],j);
    }
    void edge(int i,int c,int j){attach(i,c,j);attach(j,c^1,i);}
    Graph finish(){
        while(!pending.empty()){
            auto [i,j]=pending.back(); pending.pop_back();
            i=root(i); j=root(j);
            if(i==j) continue;
            parent[j]=i;
            for(int c=0;c<4;c++) if(edges[j][c]>=0) attach(i,c,edges[j][c]);
        }
        vector<int> queue{root(0)}, names(parent.size(),-1);
        names[queue.front()]=0;
        Graph answer;
        for(size_t k=0;k<queue.size();k++) for(int c=0;c<4;c++){
            int v=edges[queue[k]][c];
            if(v>=0){
                v=root(v);
                if(names[v]<0){names[v]=queue.size(); queue.push_back(v);}
                v=names[v];
            }
            answer.push_back(v);
        }
        return answer;
    }
};
int bouquet(vector<string> words){
    Fold f; f.vertex();
    for(auto& w:words){
        int v=0;
        for(char c:w){int next=f.vertex();f.edge(v,letters.find(c),next);v=next;}
        f.pending.emplace_back(v,0);
    }
    return intern(f.finish());
}
#include "round23_ac_disproof_join.hpp"
map<array<int,4>,int> joins;
int advance(int id,int c,int line1,int line2){
    array<int,4> key{id,c,line1,line2};
    if(auto it=joins.find(key);it!=joins.end()) return it->second;
    int result=join_covers(id,c,binary_sheets(line1),binary_sheets(line2));
    joins.emplace(key,result);
    return result;
}
bool single_primitive_mode=false;
map<int,bool> joint_cache;
bool fixed(const Map& m){
    return any_of(m.begin(),m.end(),[](auto p){return p.first==p.second;});
}
// Every positive loop stays in one strongly connected component on its signed alphabet.
pair<Map,Map> cycle_maps(const Graph& g,int x,int y){
    int n=g.size()/4;
    array<int,2> labels{x,y};
    vector<bool> seen(n);
    vector<int> order,component(n,-1);
    for(int i=0;i<n;i++)if(!seen[i]){
        vector<pair<int,int>> stack{{i,0}};seen[i]=true;
        while(!stack.empty()){
            auto& [v,j]=stack.back();
            if(j==2){order.push_back(v);stack.pop_back();continue;}
            int b=g[4*v+labels[j++]];
            if(b>=0&&!seen[b]){seen[b]=true;stack.emplace_back(b,0);}
        }
    }
    reverse(order.begin(),order.end());
    for(int i:order)if(component[i]<0){
        vector<int> todo{i};component[i]=i;
        while(!todo.empty()){
            int v=todo.back();todo.pop_back();
            for(int c:labels){
                int b=g[4*v+(c^1)];
                if(b>=0&&component[b]<0){component[b]=i;todo.push_back(b);}
            }
        }
    }
    array<Map,2> out;
    for(int v=0;v<n;v++)for(int j=0;j<2;j++){
        int b=g[4*v+labels[j]];
        if(b>=0&&component[v]==component[b])out[j].emplace_back(v,b);
    }
    return {move(out[0]),move(out[1])};
}

#include "round23_ac_disproof_placement.hpp"
bool joint(int id,int axis=-1){
    if(axis<0 && joint_cache.count(id))return joint_cache.at(id);
    if(axis>=0 && placed_scores.count({id,axis}))return placed_scores.at({id,axis});
    auto remember=[&](bool value){return axis<0?(joint_cache[id]=value):(placed_scores[{id,axis}]=value);};
    PairOrbit positions;
    auto& g=cores[id];
    for(int x:{0,1}) for(int y:{2,3}){
        using State=pair<Map,Map>;
        State start=cycle_maps(g,x,y);
        set<State> seen{start};
        vector<State> stack{start};
        while(!stack.empty()){
            auto [a,b]=move(stack.back()); stack.pop_back();
            if(single_primitive_mode ? fixed(a)||fixed(b) : fixed(a)&&fixed(b))
                if(axis<0 || positions.accepts(g,axis,a,b))return remember(true);
            if(a.empty()||b.empty()) continue;
            Map ab;
            for(auto [v,t]:a){
                auto it=lower_bound(b.begin(),b.end(),make_pair(t,-1));
                if(it!=b.end()&&it->first==t) ab.emplace_back(v,it->second);
            }
            for(State s:{State(a,ab),State(ab,b)})
                if(seen.insert(s).second) stack.push_back(move(s));
        }
    }
    return remember(false);
}
// A based labelled graph map certifies subgroup inclusion.
bool contained(int small,int large){
    if(small==large)return true;
    const auto& a=cores[small];
    const auto& b=cores[large];
    vector<int> image(a.size()/4,-1),todo{0};image[0]=0;
    for(size_t i=0;i<todo.size();i++){
        int v=todo[i];
        for(int c=0;c<4;c++){
            int t=a[4*v+c];
            if(t<0)continue;
            int target=b[4*image[v]+c];
            if(target<0)return false;
            if(image[t]<0){image[t]=target;todo.push_back(t);}
            else if(image[t]!=target)return false;
        }
    }
    return true;
}
map<pair<int,int>,vector<int>> maximal_cache;
const vector<int>& maximal_children(int k,int c){
    auto key=make_pair(k,c);
    if(maximal_cache.count(key))return maximal_cache.at(key);
    auto& best=maximal_cache[key];
    vector<int> all;
    for(int a=1;a<=3;a++)for(int b=1;b<=3;b++)if(a!=b)all.push_back(advance(k,c,a,b));
    sort(all.begin(),all.end(),[](int a,int b){return cores[a].size()<cores[b].size();});
    for(int v:all){
        if(any_of(best.begin(),best.end(),[&](int u){return contained(v,u);}))continue;
        best.erase(remove_if(best.begin(),best.end(),[&](int u){return contained(u,v);}),best.end());
        best.push_back(v);
    }
    return best;
}
int rose;
map<tuple<int,string,int>,bool> scores;
map<pair<int,int>,bool> homogeneous;
bool adjoin_axis_fills(int k,int a){
    auto key=make_pair(k,a);
    if(homogeneous.count(key))return homogeneous.at(key);
    const auto& g=cores[k];
    if(g[a]==0)return homogeneous[key]=k==rose;
    if(g[a]<0 && g[a^1]<0)return homogeneous[key]=g[a^2]==0;
    Fold f;int n=g.size()/4;
    f.parent.resize(n);iota(f.parent.begin(),f.parent.end(),0);
    f.edges.resize(n);
    for(int v=0;v<n;v++)copy_n(g.data()+4*v,4,f.edges[v].begin());
    f.edge(0,a,0);
    while(!f.pending.empty()){
        auto [v,w]=f.pending.back();f.pending.pop_back();
        v=f.root(v);w=f.root(w);
        if(v==w)continue;
        f.parent[w]=v;
        for(int c=0;c<4;c++)if(f.edges[w][c]>=0)f.attach(v,c,f.edges[w][c]);
    }
    int b=f.root(0),v=f.edges[b][a^2];
    return homogeneous[key]=v>=0 && f.root(v)==b;
}
bool test(int id,const string& s,int depth){
    if(id==rose) return true; // A basis can conjugate its matching generator at every step.
    if(s.empty()) return false;
    auto key=make_tuple(id,s,depth);
    if(auto it=scores.find(key);it!=scores.end()) return it->second;
    if(!depth && all_of(s.begin(),s.end(),[&](char c){return tolower(c)==tolower(s[0]);})
       && !adjoin_axis_fills(id,letters.find(s[0])&2))return scores[key]=false;
    if(depth && !test(id,s,depth-1)) return scores[key]=false;
    if(s.size()==1 && !joint(id)) return scores[key]=false;
    int c=letters.find(s[0]);
    if(s.size()==1){
        if(enforce_placement)return scores[key]=joint(id,c&2);
        if(!depth)return scores[key]=join_covers(id,c,binary_sheets(0),binary_sheets(0),true)==rose;
        for(int a=1;a<=3;a++)for(int b=1;b<=3;b++)if(a!=b)
            if(join_covers(id,c,binary_sheets(a),binary_sheets(b),true)==rose)return scores[key]=true;
        return scores[key]=false;
    }
    if(!depth) return scores[key]=test(advance(id,c,0,0),s.substr(1),0);
    for(int h:maximal_children(id,c))
        if(test(h,s.substr(1),depth-1))
            return scores[key]=true;
    return scores[key]=false;
}
using Vector=array<int,2>;
map<tuple<int,int,int,Vector,Vector>,int> cyclic_joins;
int cyclic_join(int id,int c,int m,Vector a,Vector b){
    auto key=make_tuple(id,c,m,a,b);
    if(auto it=cyclic_joins.find(key);it!=cyclic_joins.end())return it->second;
    return cyclic_joins[key]=join_covers(id,c,linear_sheets(m,a[0],a[1]),linear_sheets(m,b[0],b[1]));
}
map<int,vector<Vector>> covectors;
const vector<Vector>& characters(int m){
    if(covectors.count(m))return covectors.at(m);
    auto& out=covectors[m];
    for(int a=0;a<m;a++)for(int b=0;b<m;b++)if(gcd(gcd(a,b),m)==1){
        Vector v{a,b},least=v;
        for(int t=1;t<m;t++)if(gcd(t,m)==1)
            least=min(least,Vector{a*t%m,b*t%m});
        if(v==least)out.push_back(v);
    }
    return out;
}
// Right action of x,y on the cosets Cg of each cyclic subgroup in UT_3(Z/m).
struct CosetCover {
    Vector slope;
    vector<array<int,2>> action;
    int central;
};
map<int,vector<CosetCover>> families;
const vector<CosetCover>& family(int m){
    if(families.count(m))return families.at(m);
    const int side=m==1?4:m,center=m==1?2:m;
    int n=side*side*center;
    auto mul=[side,center](int v,int w){
        int a=v/(side*center),b=v/center%side,c=v%center;
        int d=w/(side*center),e=w/center%side,f=w%center;
        return ((a+d)%side*side+(b+e)%side)*center+(c+f+a*e)%center;
    };
    set<set<int>> seen;
    auto& out=families[m];
    for(int g=1;g<n;g++){
        int a=g/(side*center),b=g/center%side;
        if(gcd(gcd(a,b),side)!=1)continue;
        set<int> subgroup;
        for(int h=0;subgroup.insert(h).second;)h=mul(h,g);
        if(!seen.insert(subgroup).second)continue;
        vector<int> coset(n,-1),reps;
        for(int h=0;h<n;h++)if(coset[h]<0){
            int id=reps.size();reps.push_back(h);
            for(int t:subgroup)coset[mul(t,h)]=id;
        }
        CosetCover cover{{a,b},{},g%center};
        for(int t:reps)cover.action.push_back({coset[mul(t,side*center)],coset[mul(t,center)]});
        out.push_back(move(cover));
    }
    return out;
}
map<array<int,5>,int> coset_joins;
int coset_join(int id,int c,int m,int l,int r){
    array<int,5> key{id,c,m,l,r};
    if(coset_joins.count(key))return coset_joins.at(key);
    auto sheets=[&](int x){
        const auto& action=family(m)[x].action;
        Sheets s(action.size());
        for(size_t i=0;i<action.size();i++)for(int g=0;g<2;g++){
            s[i][2*g]=action[i][g];s[action[i][g]][2*g+1]=i;
        }
        return s;
    };
    return coset_joins[key]=join_covers(id,c,sheets(l),sheets(r));
}

map<tuple<int,string,int,int>,bool> high_scores;
bool high_test(int id,const string& s,int m,int d){
    if(id==rose)return true;
    if(!test(id,s,s.size()))return false;
    if(!d || s.empty())return true;
    auto key=make_tuple(id,s,m,d);
    if(high_scores.count(key))return high_scores.at(key);
    auto& ok=high_scores[key];
    int c=letters.find(s[0]);
    string tail=s.substr(1);
    if(m<0){
        int q=-m;
        auto& covers=family(q);
        for(size_t i=0;i<covers.size();i++)for(size_t j=0;j<covers.size();j++){
            auto a=covers[i].slope,b=covers[j].slope;
            if(gcd(abs(a[0]*b[1]-a[1]*b[0]),q==1?4:q)!=1)continue;
            if(q==1 || q%2==0){
                auto parity=[](Vector v){return v[0]%2+2*(v[1]%2);};
                int upper=advance(id,c,parity(a),parity(b));
                if(!test(upper,tail,tail.size()))continue;
            }
            int h=coset_join(id,c,q,i,j);
            if(high_test(h,tail,m,d-1))return ok=true;
        }
        return false;
    }
    for(auto a:characters(m))for(auto b:characters(m)){
        if(gcd(abs(a[0]*b[1]-a[1]*b[0]),m)!=1)continue;
        if(m%2==0){
            auto line=[](Vector v){return (v[1]%2)+2*(v[0]%2);};
            int upper=advance(id,c,line(a),line(b));
            if(!test(upper,tail,tail.size()))continue;
        }
        int h=cyclic_join(id,c,m,a,b);
        if(high_test(h,tail,m,d-1))return ok=true;
    }
    return false;
}
// Follow the same line assignment in the binary upper branch at every block.
int root_sector=-1,first_pair=-1;
bool allows_sector(int a,int b){
    return root_sector<0 || root_sector==2*(a-1)+(b-1)-(b>a);
}
string requested_word;
int anchored_modulus=4;
map<tuple<int,int,string,int>,bool> anchored_scores;
bool anchored(int k,int upper,const string& s,int high){
    if(k==rose)return true;
    if(s.empty() || !test(k,s,0))return false;
    if((root_sector<0 || s!=requested_word) && !test(upper,s,s.size()))return false;
    if(!high && (k==upper || upper==rose))return test(k,s,s.size());
    auto key=make_tuple(k,upper,s,high);
    if(anchored_scores.count(key))return anchored_scores.at(key);
    auto& ok=anchored_scores[key];
    int c=letters.find(s[0]);string tail=s.substr(1);
    for(int a=1;a<=3;a++)for(int b=1;b<=3;b++){
        if(a==b || (s==requested_word && !allows_sector(a,b)))continue;
        int next_upper=advance(upper,c,a,b);
        if(!test(next_upper,tail,tail.size()))continue;
        if(!high){
            if(anchored(advance(k,c,a,b),next_upper,tail,0))return ok=true;
        }else if(anchored_modulus<0){
            int q=-anchored_modulus;
            const auto& choices=family(q);
            auto line=[](Vector v){return v[0]%2+2*(v[1]%2);};
            for(size_t i=0;i<choices.size();i++)if(line(choices[i].slope)==a)
                for(size_t j=0;j<choices.size();j++)if(line(choices[j].slope)==b)
                    if(anchored(coset_join(k,c,q,i,j),next_upper,tail,high-1))return ok=true;
        }else{
            auto line=[](Vector v){return v[1]%2+2*(v[0]%2);};
            int m=anchored_modulus;
            for(auto x:characters(m))if(line(x)==a)
                for(auto y:characters(m))if(line(y)==b && gcd(abs(x[0]*y[1]-x[1]*y[0]),m)==1)
                    if(anchored(cyclic_join(k,c,m,x,y),next_upper,tail,high-1))
                        return ok=true;
        }
    }
    return false;
}

struct BranchStep {int modulus;Vector a,b;int vertices;};
vector<BranchStep> witness(int k,int upper,const string& s,int high){
    vector<BranchStep> path;
    for(size_t pos=0;pos<s.size() && k!=rose;pos++){
        int c=letters.find(s[pos]),m=high?4:2;
        string tail=s.substr(pos+1);bool found=false;
        auto line=[](Vector v){return v[1]%2+2*(v[0]%2);};
        for(int a=1;a<=3 && !found;a++)for(int b=1;b<=3 && !found;b++)if(a!=b){
            if(pos==0 && !allows_sector(a,b))continue;
            int next_upper=advance(upper,c,a,b);
            if(!test(next_upper,tail,tail.size()))continue;
            for(auto x:characters(m))if(line(x)==a && !found)
                for(auto y:characters(m))if(line(y)==b && !found){
                    int h=high?cyclic_join(k,c,4,x,y):advance(k,c,a,b);
                    if(!anchored(h,next_upper,tail,max(0,high-1)))continue;
                    path.push_back({m,x,y,(int)cores[h].size()/4});
                    k=h;upper=next_upper;found=true;
                }
        }
        if(!found)throw runtime_error("missing successful child");
        high=max(0,high-1);
    }
    if(k!=rose)throw runtime_error("missing terminal rose");
    return path;
}
#include "round23_ac_disproof_short.hpp"
#include "round23_ac_disproof_short_pairs.hpp"
#include "round23_ac_disproof_prefinal.hpp"
// The order-32 quotient projects onto the mod-4 plane. Keep the matching
// mod-4 branch as well as its parity projection when extending a finer row.
map<tuple<int,int,int,string,int,int>,bool> layer_scores;
bool layers(int fine,int middle,int coarse,const string& s,int q32,int q4){
    if(fine==rose)return true;
    if(s.empty() || !test(fine,s,0))return false;
    if(!q32 && fine==middle)return anchored(middle,coarse,s,q4);
    if(!q4)return anchored(fine,middle,s,0);
    auto key=make_tuple(fine,middle,coarse,s,q32,q4);
    if(layer_scores.count(key))return layer_scores.at(key);
    auto& answer=layer_scores[key];
    int c=letters.find(s.front());
    string tail=s.substr(1);
    for(auto a:characters(4))for(auto b:characters(4)){
        auto bin=[](Vector v){return v[1]%2+2*(v[0]%2);};
        if(bin(a)==bin(b) || (s==requested_word && !allows_sector(bin(a),bin(b))))continue;
        int next_coarse=advance(coarse,c,bin(a),bin(b));
        if(!test(next_coarse,tail,tail.size()))continue;
        int next_middle=cyclic_join(middle,c,4,a,b);
        if(!anchored(next_middle,next_coarse,tail,q4-1))continue;
        if(!q32){
            int child=cyclic_join(fine,c,4,a,b);
            if(layers(child,next_middle,next_coarse,tail,0,q4-1))return answer=true;
        }else{
            const auto& cover=family(1);
            auto orth=[](Vector n,Vector v){return (n[0]*v[0]+n[1]*v[1])%4==0;};
            for(size_t i=0;i<cover.size();i++)if(orth(a,cover[i].slope))
                for(size_t j=0;j<cover.size();j++)if(orth(b,cover[j].slope)){
                    if(s==requested_word && first_pair>=0 && int(12*i+j)!=first_pair)continue;
                    int child=coset_join(fine,c,1,i,j);
                    if(layers(child,next_middle,next_coarse,tail,q32-1,q4-1))return answer=true;
                }
        }
    }
    return false;
}

#include "round23_ac_disproof_central_trace.hpp"
#include "round23_ac_disproof_dihedral_entry.hpp"
void release_cache(int& source){
    if(graph_bytes < 256ULL*1024*1024 && scores.size()<1000000)return;
    Graph base=cores[source];
    graph_buckets.clear();cores.clear();scores.clear();joins.clear();joint_cache.clear();
    placed_scores.clear();maximal_cache.clear();cyclic_joins.clear();coset_joins.clear();high_scores.clear();
    before_scores.clear();before_central_scores.clear();slope_bounds.clear();homogeneous.clear();clipped.clear();spans_parity.clear();short_binary_cache.clear();short_high_cache.clear();
    layer_scores.clear();anchored_scores.clear();graph_bytes=0;
    rose=intern({0,0,0,0});source=intern(base);
}
void census(int& source,string prefix,int n,int limit){
    if((int)prefix.size()<n){for(char c:letters) census(source,prefix+c,n,limit); return;}
    int d=0;
    while(d<=limit && test(source,prefix,d))d++;
    cout<<prefix<<" "<<(d>limit?"+":to_string(d))<<"\n";
    release_cache(source);
}
#include "round23_ac_disproof_gap_blocks.hpp"
int main(int argc,char** argv){
    if(argc<3 || argc>4) return 2;
    if(const char* v=getenv("AC_R23_SECTOR"))root_sector=stoi(v);
    if(const char* v=getenv("AC_R23_FIRST_PAIR"))first_pair=stoi(v);
    rose=bouquet({"x","y"});
    if(!test(bouquet({"xxyyX","y"}),"xyXyX",5)) throw runtime_error("control");
    if(string(argv[1])=="gap-blocks"){mask_census(stoi(argv[2]));return 0;}
    if(argc==4 && string(argv[1])=="central-replay"){
        compute_recorded_branch(stoi(argv[2]),stoi(argv[3]));return 0;
    }
    if(string(argv[1])=="q32-index"){
        const auto& f=family(1);
        for(auto& v:f)cout<<(v.slope[0]%2+2*(v.slope[1]%2))<<" ";
        cout<<endl;return 0;
    }
    if(argc==4 && string(argv[1])=="startcore"){
        ifstream f(argv[3]);int n;if(!(f>>n) || n<1)return 2;
        Graph graph(4*n);for(int& t:graph)if(!(f>>t))return 2;
        int root=intern(graph),mods=stoi(argv[2]);string word;
        int control=bouquet({"xxyyX","y"});
        if(!anchored(control,control,"xyXyX",min(5,mods)))throw runtime_error("cyclic height control");
        while(cin>>word){
            requested_word=word;int length=word.size(),d=0;
            while(d<=length && test(root,word,d))d++;
            string outcome="+";
            if(d<=length)outcome="b"+to_string(d);
            else for(int m=1;m<=min(length,mods);m++)if(!anchored(root,root,word,m)){
                outcome="m"+to_string(m);break;
            }
            cout<<word<<" "<<outcome<<endl;release_cache(root);
        }
        return 0;
    }
    if(argc==4 && string(argv[1])=="fibre")return dihedral_entry(stoi(argv[2]),argv[3]);
    if(string(argv[1])=="root-report"){
        int depth=stoi(argv[2]);string suffix,a,b;
        while(cin>>suffix>>a>>b){
            requested_word=suffix;int k=bouquet({a,b});
            if(!anchored(k,k,suffix,depth))cout<<suffix<<" excluded";
            else{
                cout<<suffix<<" +";
                for(auto r:witness(k,k,suffix,depth))
                    cout<<" "<<r.modulus<<","<<r.a[0]<<","<<r.a[1]<<","<<r.b[0]<<","<<r.b[1]<<","<<r.vertices;
            }
            cout<<endl;release_cache(k);
        }
        return 0;
    }
    if(string(argv[1])=="rooted"){
        int high=stoi(argv[2]),central=argc==4?stoi(argv[3]):0;
        if(central<0 || central>high)return 2;
        auto scan=[&](int k,const string& s){
            int depth=min(high,(int)s.size());
            return central?layers(k,k,k,s,min(central,depth),depth):anchored(k,k,s,depth);
        };
        if(!scan(bouquet({"xxyyX","y"}),"xyXyX"))throw runtime_error("rooted control");
        string s,a,b;
        while(cin>>s>>a>>b){
            int k=bouquet({a,b});requested_word=s;
            cout<<s<<" "<<(scan(k,s)?"+":"excluded")<<endl;
            release_cache(k);
        }
        return 0;
    }
    if(string(argv[1])=="placement" || string(argv[1])=="place-pair"){
        enforce_placement=true;scores.clear();anchored_scores.clear();
        // (xy, y) is a basis. Conjugating Xyx by x gives back y.
        if(!joint(bouquet({"xy","Xyx"}),0) || joint(bouquet({"x","yyy"}),0))
            throw runtime_error("common-base controls");
        int four=stoi(argv[2]),source=bouquet({"xxxYYYY","xyxYXY"});string s;
        while(cin>>s){
            if(string(argv[1])=="place-pair"){
                string a,b;cin>>a>>b;
                cout<<s<<" "<<(joint(bouquet({a,b}),letters.find(s[0])&2)?"+":"excluded")<<endl;
            }else{
                requested_word=s;
                cout<<s<<" "<<(anchored(source,source,s,four)?"+":"excluded")<<endl;
                release_cache(source);
            }
        }
        return 0;
    }
    if(string(argv[1])=="one-primitive" || string(argv[1])=="axis-tail"){
        single_primitive_mode=string(argv[1])=="one-primitive";
        joint_cache.clear();
        int four=stoi(argv[2]),source=bouquet({"xxxYYYY","xyxYXY"});
        if(single_primitive_mode && (!joint(bouquet({"x","yyy"})) || joint(source)))
            throw runtime_error("one-primitive controls");
        if(!single_primitive_mode && (!adjoin_axis_fills(bouquet({"x","yyy"}),2) || adjoin_axis_fills(source,0)))
            throw runtime_error("axis-tail controls");
        string tagged;
        while(cin>>tagged){
            string s=tagged;
            if(!single_primitive_mode){required_axis=letters.find(s.back())&2;s.pop_back();before_scores.clear();before_central_scores.clear();}
            requested_word=s;int central=argc==4?stoi(argv[3]):0;
            bool ok=before_central(source,s,min((int)s.size(),four),central);
            cout<<tagged<<" "<<(ok?"+":"excluded")<<endl;
            release_cache(source);
        }
        return 0;
    }
    if(string(argv[1])=="prefinal"){
        int four=stoi(argv[2]);int source=bouquet({"xxxYYYY","xyxYXY"});
        if(joint(bouquet({"x","yyy"})) || !before_final(bouquet({"xxyyX","y"}),"xyXy",min(4,four),4))
            throw runtime_error("prefinal controls");
        string s;
        while(cin>>s){
            cout<<s<<" "<<(before_final(source,s,min((int)s.size(),four),s.size())?"+":"excluded")<<endl;
            release_cache(source);
        }
        return 0;
    }
    if(argc==4 && (string(argv[1])=="split-switch" || string(argv[1])=="linked-switch")){
        link_switches=string(argv[1])=="linked-switch";
        int depth=stoi(argv[2]),bound=stoi(argv[3]),source=bouquet({"xxxYYYY","xyxYXY"});
        switch_only=true;require_short_slopes=true;cap_word="xyXyX";
        int ctrl=bouquet({"xxyyX","y"});
        if(!split_switch(ctrl,cap_word,min(5,depth),16,link_switches?ctrl:-1))throw runtime_error("short-pair control");
        ak_switch_bounds=true;string word;
        while(cin>>word){
            cap_word=word;delineated.clear();short_binary_cache.clear();short_high_cache.clear();
            cout<<word<<" "<<(split_switch(source,word,depth,bound,link_switches?source:-1)?"+":"excluded")<<endl;
        }
        return 0;
    }
    if((string(argv[1])=="short" || string(argv[1])=="switch" || string(argv[1])=="switch-slope") && argc==4){
        require_short_slopes=string(argv[1])=="switch-slope";
        switch_only=string(argv[1])!="short";cap_word="xyXyX";
        int d=stoi(argv[2]),bound=stoi(argv[3]);
        int source=bouquet({"xxxYYYY","xyxYXY"}),ctrl=bouquet({"xxyyX","y"});
        if(!short_high(ctrl,"xyXyX",min(5,d),16))throw runtime_error("short-word control");
        string s;
        while(cin>>s){
            cap_word=s;short_binary_cache.clear();short_high_cache.clear();
            cout<<s<<" "<<(short_high(source,s,d,bound)?"+":"excluded")<<endl;
            release_cache(source);
        }
        return 0;
    }
    if(string(argv[1])=="fixed" && argc==4){
        int m=stoi(argv[2]),d=stoi(argv[3]);
        int source=bouquet({"xxxYYYY","xyxYXY"}),ctrl=bouquet({"xxyyX","y"});
        if(!high_test(ctrl,"xyXyX",m,min(5,d)))throw runtime_error("fixed-profile control");
        string s;
        while(cin>>s){
            cout<<s<<" "<<(high_test(source,s,m,d)?"+":"excluded")<<endl;
            release_cache(source);
        }
        return 0;
    }
    if(string(argv[1])=="witness"){
        int d=stoi(argv[2]);int source=bouquet({"xxxYYYY","xyxYXY"});
        int control=bouquet({"xxyyX","y"});
        if(!anchored(control,control,"xyXyX",min(5,d)))throw runtime_error("modular branch control");
        string s;
        while(cin>>s){
            requested_word=s;
            cout<<s;
            if(anchored(source,source,s,d)){
                cout<<" +";
                for(auto r:witness(source,source,s,d))
                    cout<<" "<<r.modulus<<","<<r.a[0]<<","<<r.a[1]<<","<<r.b[0]<<","<<r.b[1]<<","<<r.vertices;
            }else cout<<" excluded";
            cout<<endl;
            release_cache(source);
        }
        return 0;
    }
    if((string(argv[1])=="layers" || string(argv[1])=="layers-report") && argc==4){
        int q32=stoi(argv[2]),q4=stoi(argv[3]);
        if(q32<0 || q32>q4)return 2;
        int control=bouquet({"xxyyX","y"}),source=bouquet({"xxxYYYY","xyxYXY"});
        if(!layers(control,control,control,"xyXyX",min(5,q32),min(5,q4)))
            throw runtime_error("layered positive control");
        string s;
        while(cin>>s){
            requested_word=s;
            bool ok=layers(source,source,source,s,q32,q4);cout<<s<<" "<<(ok?"+":"excluded");
            if(ok && string(argv[1])=="layers-report")
                for(auto step:layer_witness(source,source,source,s,q32,q4)){
                    cout<<" ";for(size_t j=0;j<step.size();j++){if(j)cout<<",";cout<<step[j];}
                }
            cout<<endl;
            release_cache(source);
        }
        return 0;
    }
    if(string(argv[1])=="anchored"){
        if(argc==4)anchored_modulus=stoi(argv[3]);
        int source=bouquet({"xxxYYYY","xyxYXY"}),depth=stoi(argv[2]);
        string s;
        if(!anchored(bouquet({"xxyyX","y"}),bouquet({"xxyyX","y"}),"xyXyX",min(5,depth)))
            throw runtime_error("anchored control");
        while(cin>>s){
            requested_word=s;
            cout<<s<<" "<<(anchored(source,source,s,depth)?"+":"excluded")<<endl;
            release_cache(source);
        }
        return 0;
    }
    if(string(argv[1])=="selected"){
        int source=bouquet({"xxxYYYY","xyxYXY"}),limit=stoi(argv[2]);
        string s;
        while(cin>>s)census(source,s,s.size(),limit);
        return 0;
    }
    if(string(argv[1])=="refine"){
        int m=stoi(argv[2]);
        if(!high_test(bouquet({"xxyyX","y"}),"xyXyX",m,5))throw runtime_error("modular control");
        int k=bouquet({"xxxYYYY","xyxYXY"});
        string s;
        while(cin>>s){
            size_t d=1;
            while(d<=s.size() && high_test(k,s,m,d))d++;
            cout<<s<<" "<<(d>s.size()?"+":to_string(d))<<"\n";
            release_cache(k);
        }
        return 0;
    }
    int source=bouquet({"xxxYYYY","xyxYXY"});
    census(source,argv[2],stoi(argv[1]),argc==4?stoi(argv[3]):stoi(argv[1]));
}
