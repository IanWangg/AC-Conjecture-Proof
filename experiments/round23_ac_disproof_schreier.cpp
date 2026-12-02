// Word-bouquet verifier. Words use the four bytes '0' through '3' internally.
#include <algorithm>
#include <deque>
#include <array>
#include <iostream>
#include <fstream>
#include <map>
#include <numeric>
#include <set>
#include <stdexcept>
#include <string>
#include <tuple>
#include <vector>
#include <cstdint>
#include <unordered_map>
#include <unordered_set>
using namespace std;
using G=vector<array<int,4>>;
using Word=string;
const string alphabet="xXyY";
Word encode(const string& w){
    Word v;
    for(char c:w) v+=char('0'+alphabet.find(c));
    return v;
}
Word inv(Word w){
    reverse(w.begin(),w.end());
    for(char& c:w)c^=1;
    return w;
}
Word red(const Word& w){
    Word result;
    for(char c:w){
        if(!result.empty() && result.back()==(c^1)) result.pop_back();
        else result+=c;
    }
    return result;
}
const array<int,4> missing{-1,-1,-1,-1};
vector<G> groups;
size_t graph_bytes=0;
unordered_map<uint64_t,vector<int>> numbers;
int save(G g){
    uint64_t hash=g.size();
    for(const auto& row:g)for(int v:row)
        hash=hash*11400714819323198485ULL+uint32_t(v+2);
    auto& ids=numbers[hash];
    for(int i:ids)if(groups[i]==g)return i;
    int id=groups.size();
    ids.push_back(id);
    graph_bytes+=g.size()*sizeof(g[0]);
    groups.push_back(move(g));
    return id;
}
// Build a prefix trie, then impose equality of terminal vertices and the root.
// Repeated left-to-right congruence sweeps give its deterministic quotient.
int wordfold(const vector<Word>& words){
    G trie{missing};
    vector<int> ends;
    for(const auto& raw:words){
        int i=0;
        for(char c:red(raw)){
            int d=c-'0';
            int j=trie[i][d];
            if(j<0){
                j=trie.size();
                trie[i][d]=j;trie.push_back(missing);trie[j][d^1]=i;
            }
            i=j;
        }
        ends.push_back(i);
    }
    vector<int> parent(trie.size());
    iota(parent.begin(),parent.end(),0);
    for(int t:ends) parent[t]=0;
    auto root=[&](int t){
        while(t!=parent[t]){parent[t]=parent[parent[t]];t=parent[t];}
        return t;
    };
    G out;
    bool changed;
    do{
        changed=false;
        out.assign(trie.size(),missing);
        for(size_t i=0;i<trie.size();i++)
            for(int c=0;c<4;c++) if(trie[i][c]>=0){
                int a=root(i),b=root(trie[i][c]),v=out[a][c];
                if(v<0) out[a][c]=b;
                else if((v=root(v))!=b){
                    parent[max(b,v)]=min(b,v);
                    changed=true;
                }
            }
    }while(changed);
    vector<int> order{0},id(trie.size(),-1);
    id[0]=0;
    G answer;
    for(size_t i=0;i<order.size();i++){
        auto row=out[order[i]];
        for(int& j:row) if(j>=0){
            if(id[j]<0){id[j]=order.size();order.push_back(j);}
            j=id[j];
        }
        answer.push_back(row);
    }
    return save(move(answer));
}
map<int,vector<Word>> bases;
const vector<Word>& basis(int k){
    if(bases.count(k))return bases.at(k);
    const auto& g=groups[k];
    vector<Word> paths(g.size());
    vector<bool> seen(g.size());seen[0]=true;
    vector<int> q{0};
    for(size_t t=0;t<q.size();t++){
        int i=q[t];
        for(int c=0;c<4;c++){
            int j=g[i][c];
            if(j>=0 && !seen[j]){
                paths[j]=paths[i]+char('0'+c);seen[j]=true;q.push_back(j);
            }
        }
    }
    auto& out=bases[k];
    for(size_t i=0;i<g.size();i++) for(int c:{0,2}) if(g[i][c]>=0){
        Word w=red(paths[i]+char('0'+c)+inv(paths[g[i][c]]));
        if(!w.empty())out.push_back(w);
    }
    return out;
}
using Normal=array<int,2>;
// For each ambient parity kernel L, construct H_1(L,F_2) with one bit per
// chord in its two-vertex covering graph. Quotient the deck group by a line.
struct ParityCover{
    Normal normal4;
    int parity;
    vector<array<int,2>> action;
};
const vector<ParityCover>& parity_covers(){
    static vector<ParityCover> out;
    if(!out.empty())return out;
    for(int parity=1;parity<=3;parity++){
        int shift[2]={parity>>1,parity&1};
        int tree=shift[0]?0:1;
        int tag[2][2]{},used=0;
        vector<Normal> exps;
        for(int h=0;h<2;h++)for(int g=0;g<2;g++){
            if(h==0 && g==tree)continue;
            tag[h][g]=1<<(used++);
            Normal v{0,0};v[g]++;
            v[tree]+=h-(h^shift[g]);exps.push_back(v);
        }
        for(int line=1;line<8;line++){
            Normal v{0,0};
            for(int b=0;b<3;b++)if(line&(1<<b))
                for(int g=0;g<2;g++)v[g]+=exps[b][g];
            if(((v[0]+8)%2+2*((v[1]+8)%2))!=parity)continue;
            ParityCover cover{{(v[1]+8)%4,(8-v[0])%4},parity,{}};
            vector<pair<int,int>> states{{0,0}};
            for(size_t i=0;i<states.size();i++){
                auto [h,k]=states[i];
                array<int,2> transfer;
                for(int g=0;g<2;g++){
                    int j=k^tag[h][g];
                    auto next=make_pair(h^shift[g],min(j,j^line));
                    auto it=find(states.begin(),states.end(),next);
                    transfer[g]=it-states.begin();
                    if(it==states.end())states.push_back(next);
                }
                cover.action.push_back(transfer);
            }
            if(states.size()!=8)throw runtime_error("parity-cover degree");
            out.push_back(move(cover));
        }
    }
    if(out.size()!=12)throw runtime_error("parity-cover count");
    return out;
}
using Matrix=array<int,3>;
Matrix times(Matrix a,Matrix b,int m){
    return {(a[0]+b[0])%m,(a[1]+b[1])%m,(a[2]+b[2]+a[0]*b[1])%m};
}
Matrix inverse_matrix(Matrix g,int m){
    return {(m-g[0])%m,(m-g[1])%m,(m+g[0]*g[1]-g[2])%m};
}
set<Matrix> cyclic(Matrix g,int m){
    set<Matrix> group;
    for(Matrix t{0,0,0};group.insert(t).second;)t=times(t,g,m);
    return group;
}
Matrix matrix_for(Normal tag,int m){
    return {tag[0]/m,tag[0]%m,tag[1]};
}
vector<Word> stabilizer(int k,int m,Normal tag){
    const auto H=cyclic(matrix_for(tag,m),m);
    const auto& bs=basis(k);
    vector<Matrix> action;
    for(auto& w:bs){
        Matrix h{0,0,0};
        for(char c:w){
            Matrix t=c<'2'?Matrix{1,0,0}:Matrix{0,1,0};
            if(c=='1'||c=='3')t=inverse_matrix(t,m);
            h=times(h,t,m);
        }
        action.push_back(h);
    }
    vector<Matrix> reps{{0,0,0}};
    vector<Word> transversal{""},generators;
    for(size_t i=0;i<reps.size();i++)for(size_t j=0;j<bs.size();j++){
        Matrix next=times(reps[i],action[j],m);
        size_t u=0;
        while(u<reps.size()&&!H.count(times(next,inverse_matrix(reps[u],m),m)))u++;
        Word w=red(transversal[i]+bs[j]);
        if(u==reps.size()){reps.push_back(next);transversal.push_back(w);}
        else{
            Word generator=red(w+inv(transversal[u]));
            if(!generator.empty())generators.push_back(move(generator));
        }
    }
    return generators;
}

map<tuple<int,int,Normal>,vector<Word>> kernels;
const vector<Word>& kernel(int k,int m,Normal normal){
    if(m==1)return basis(k);
    auto key=make_tuple(k,m,normal);
    if(kernels.count(key))return kernels.at(key);
    if(m<0)return kernels[key]=stabilizer(k,-m,normal);
    const auto& bs=basis(k);
    vector<int> delta;
    for(const auto& w:bs){
        int z=0;
        for(char c:w)z+=((c-'0')%2?-1:1)*normal[(c-'0')/2];
        delta.push_back((z%m+m)%m);
    }
    vector<Word> transversal(m);
    vector<bool> known(m);known[0]=true;
    vector<int> queue{0};
    auto& result=kernels[key];
    for(size_t i=0;i<queue.size();i++)for(size_t j=0;j<bs.size();j++){
        int t=queue[i],u=(t+delta[j])%m;
        Word w=red(transversal[t]+bs[j]);
        if(!known[u]){transversal[u]=w;known[u]=true;queue.push_back(u);}
        else{
            w=red(w+inv(transversal[u]));
            if(!w.empty())result.push_back(w);
        }
    }
    return result;
}
using Pair=array<Word,2>;
using Normals=array<Normal,2>;
map<int,vector<Normals>> choices;
const vector<Normals>& normals(int m){
    if(choices.count(m))return choices.at(m);
    auto& out=choices[m];
    if(m<0){
        int q=-m;
        map<set<Matrix>,Normal> possible;
        for(int a=0;a<q;a++)for(int b=0;b<q;b++)for(int c=0;c<q;c++)
            if(gcd(gcd(a,b),q)==1)possible[cyclic({a,b,c},q)]={a*q+b,c};
        for(auto& [h,a]:possible)for(auto& [j,b]:possible){
            auto x=matrix_for(a,q),y=matrix_for(b,q);
            if(gcd(abs(x[0]*y[1]-x[1]*y[0]),q)==1)out.push_back({a,b});
        }
        return out;
    }
    if(m==1){out.push_back({Normal{0,0},Normal{0,0}});return out;}
    map<set<pair<int,int>>,Normal> lines;
    for(int a=0;a<m;a++)for(int b=0;b<m;b++)if(gcd(gcd(a,b),m)==1){
        set<pair<int,int>> l;
        for(int j=0;j<m;j++)l.emplace(j*a%m,j*b%m);
        lines[l]={b,(m-a)%m};
    }
    for(auto& [u,a]:lines)for(auto& [v,b]:lines){
        if(gcd(abs(a[0]*b[1]-a[1]*b[0]),m)==1)out.push_back({a,b});
    }
    return out;
}
map<tuple<int,Pair,int,Normals>,int> transported;
// Independent product construction for larger binary audits.
// Materialize the sheets and merge explicit vertex-class membership lists.
bool use_graph_cover=false;
extern int rose;
int step(int,const Pair&,int,const Normals&);
// Materialize directed sheet actions, then meld vertex classes by explicitly
// relabelling members of the smaller list. No parent forest or sparse edge
// interning is used in this verifier.
int meld_product(int k,const Pair& stems,int m,const Normals& ns,bool only_rose){
    int degree=m==-1?8:m;
    if(groups[k].size()>(2147483647ULL-32)/(2*degree))throw overflow_error("product vertex numbering");
    const auto& g=groups[k];
    G table(1,missing);
    table.reserve(3+stems[0].size()+stems[1].size()+2*degree*g.size());
    vector<pair<int,int>> pending;
    for(int i=0;i<2;i++){
        int start=table.size();table.emplace_back(missing);
        pending.emplace_back(0,start);
        for(char ch:stems[i]){
            int c=ch-'0',next=table.size();table.emplace_back(missing);
            table[start][c]=next;table[next][c^1]=start;start=next;
        }
        int base=table.size();
        pending.emplace_back(start,base);
        table.resize(table.size()+degree*g.size(),missing);
        for(size_t v=0;v<g.size();v++)for(int c:{0,2})if(g[v][c]>=0){
            int tail=base+degree*v,head=base+degree*g[v][c];
            for(int h=0;h<degree;h++){
                int dst=m==-1?parity_covers().at(ns[i][0]).action[h][c/2]:(h+ns[i][c/2])%m;
                table[tail+h][c]=head+dst;
                table[head+dst][c^1]=tail+h;
            }
        }
    }
    int n=table.size();
    vector<int> label(n),size(n,1),next(n,-1),end(n);
    iota(label.begin(),label.end(),0);iota(end.begin(),end.end(),0);
    auto complete=[&](){
        int r=label[0];auto& row=table[r];
        return row[0]>=0 && row[2]>=0 && label[row[0]]==r && label[row[2]]==r;
    };
    int count=0;
    while(!pending.empty()){
        auto [a,b]=pending.back();pending.pop_back();
        a=label[a];b=label[b];if(a==b)continue;
        if(size[b]>size[a])swap(a,b);
        for(int v=b;v>=0;v=next[v])label[v]=a;
        next[end[a]]=b;end[a]=end[b];size[a]+=size[b];
        for(int c=0;c<4;c++){
            auto& x=table[a][c];int y=table[b][c];
            if(y<0)continue;
            if(x<0)x=y;else if(label[x]!=label[y])pending.emplace_back(x,y);
        }
        if(++count%64==0 && complete())return rose;
    }
    if(complete())return rose;
    if(only_rose)return -1;
    vector<int> order{label[0]},id(n,-1);
    id[order.front()]=0;G answer;
    for(size_t i=0;i<order.size();i++){
        auto row=table[order[i]];
        for(int& v:row)if(v>=0){
            v=label[v];
            if(id[v]<0){id[v]=order.size();order.push_back(v);}
            v=id[v];
        }
        answer.push_back(row);
    }
    return save(move(answer));
}

int graph_product_step(int k,const Pair& p,int m,const Normals& ns){
    return meld_product(k,p,m,ns,false);
}

int step(int k,const Pair& p,int m,const Normals& ns){
    auto key=make_tuple(k,p,m,ns);
    if(transported.count(key))return transported.at(key);
    if(m==-1 || (use_graph_cover && m>0))return transported[key]=graph_product_step(k,p,m,ns);
    vector<Word> ws;
    for(int i=0;i<2;i++)for(auto& w:kernel(k,m,ns[i]))
        ws.push_back(p[i]+w+inv(p[i]));
    return transported[key]=wordfold(ws);
}
map<tuple<int,Pair,int,Normals>,bool> final_products;
bool final_product(int k,const Pair& p,int m,const Normals& ns){
    auto key=make_tuple(k,p,m,ns);
    if(transported.count(key))return transported.at(key)==rose;
    if(!use_graph_cover || m<=0)return step(k,p,m,ns)==rose;
    if(!final_products.count(key))final_products[key]=meld_product(k,p,m,ns,true)==rose;
    return final_products.at(key);
}
map<Word,set<Pair>> assignments;
const set<Pair>& choices_for(const Word& block){
    if(assignments.count(block)) return assignments.at(block);
    auto& out=assignments[block];
    for(unsigned a=0;a<(1u<<block.size());a++){
        Pair p;
        for(size_t j=block.size();j-->0;)p[(a>>j)&1]+=block[j];
        if(red(p[0])!=p[0]||red(p[1])!=p[1])continue;
        sort(p.begin(),p.end());out.insert(p);
    }
    return out;
}
using Action=vector<int>;
bool any_primitive_mode=false;
map<int,bool> incidence;
#include "round23_ac_disproof_placement_audit.hpp"
bool integral(int k,int axis=-1){
    if(axis<0 && incidence.count(k))return incidence.at(k);
    if(axis>=0 && based_incidence.count({k,axis}))return based_incidence.at({k,axis});
    auto remember=[&](bool v){return axis<0?(incidence[k]=v):(based_incidence[{k,axis}]=v);};
    BasedRelation relation;
    const auto& g=groups[k];
    for(int x:{0,1})for(int y:{2,3}){
        int size=g.size();
        vector<int> in(size),out(size),remove;
        vector<bool> alive(size,true);
        for(int i=0;i<size;i++){
            for(int c:{x,y}){in[i]+=g[i][c^1]>=0;out[i]+=g[i][c]>=0;}
            if(!in[i] || !out[i])remove.push_back(i);
        }
        while(!remove.empty()){
            int i=remove.back();remove.pop_back();
            if(!alive[i])continue;
            alive[i]=false;
            for(int c:{x,y}){
                int a=g[i][c],b=g[i][c^1];
                if(a>=0 && !--in[a])remove.push_back(a);
                if(b>=0 && !--out[b])remove.push_back(b);
            }
        }
        vector<int> names(size,-1);int n=0;
        for(int i=0;i<size;i++)if(alive[i])names[i]=n++;
        if(!n)continue;
        Action a(n+1,n),b=a;
        for(int i=0;i<size;i++)if(alive[i]){
            if(g[i][x]>=0 && alive[g[i][x]])a[names[i]]=names[g[i][x]];
            if(g[i][y]>=0 && alive[g[i][y]])b[names[i]]=names[g[i][y]];
        }
        using State=pair<Action,Action>;
        set<State> seen;vector<State> todo{{a,b}};
        while(!todo.empty()){
            auto [l,r]=move(todo.back());todo.pop_back();
            if(!seen.emplace(l,r).second)continue;
            bool fix_l=false,fix_r=false,extend=false;Action rl(n+1,n);
            for(int i=0;i<n;i++){
                fix_l|=l[i]==i;fix_r|=r[i]==i;
                rl[i]=l[r[i]];extend|=rl[i]!=n;
            }
            if(any_primitive_mode ? fix_l||fix_r : fix_l&&fix_r)
                if(axis<0 || relation.accepts(g,axis,names,l,r))return remember(true);
            if(extend){todo.emplace_back(l,rl);todo.emplace_back(rl,r);}
        }
    }
    return remember(false);
}
using Blocks=vector<Word>;
map<Blocks,int> block_ids;
int block_id(const Blocks& b){
    auto [it,added]=block_ids.emplace(b,block_ids.size());
    return it->second;
}
map<array<int,4>,bool> results;
int rose;
// The remaining same-axis joins all lie in <K,axis>. Impose one base loop,
// storing only vertices whose transition rows participate in the quotient.
map<pair<int,int>,bool> axis_possible;
bool axis_completion_possible(int k,int a){
    auto key=make_pair(k,a);
    if(axis_possible.count(key))return axis_possible.at(key);
    const auto& graph=groups[k];
    struct Node{int parent,weight;array<int,4> row;};
    unordered_map<int,Node> nodes;
    auto touch=[&](int v)->Node&{
        auto it=nodes.find(v);
        if(it!=nodes.end())return it->second;
        return nodes.emplace(v,Node{v,1,graph[v]}).first->second;
    };
    auto root=[&](int v){
        int t=v;
        while(touch(t).parent!=t)t=touch(t).parent;
        while(v!=t){auto& n=touch(v);int next=n.parent;n.parent=t;v=next;}
        return t;
    };
    vector<pair<int,int>> todo;
    auto& start=touch(0);
    for(int c:{a,a^1}){
        if(start.row[c]>=0)todo.emplace_back(0,start.row[c]);
        start.row[c]=0;
    }
    while(!todo.empty()){
        auto [i,j]=todo.back();todo.pop_back();
        i=root(i);j=root(j);
        if(i==j)continue;
        if(touch(i).weight<touch(j).weight)swap(i,j);
        auto& u=touch(i);auto& v=touch(j);
        v.parent=i;u.weight+=v.weight;
        for(int c=0;c<4;c++)if(v.row[c]>=0){
            if(u.row[c]<0)u.row[c]=v.row[c];
            else if(u.row[c]!=v.row[c])todo.emplace_back(u.row[c],v.row[c]);
        }
    }
    int base=root(0),edge=touch(base).row[a^2];
    return axis_possible[key]=edge>=0 && root(edge)==base;
}

bool check(int k,const Blocks& blocks,int m,int d){
    if(!d && m==2)return check(k,blocks,1,0);
    if(blocks.empty()) return k==rose;
    if(k==rose && all_of(blocks.begin(),blocks.end(),[](const Word& w){return w.size()==1;}))return true;
    array<int,4> key{k,block_id(blocks),m,d};
    if(results.count(key))return results.at(key);
    auto& result=results[key];
    if(!d){
        int a=(blocks.front()[0]-'0')&2;
        bool homogeneous=true;
        for(const auto& word:blocks)for(char c:word)if(((c-'0')&2)!=a)homogeneous=false;
        if(homogeneous && !axis_completion_possible(k,a))return false;
    }
    if(m==2 && d>1 && !check(k,blocks,2,d-1))return false;
    if((m<0 || m>2) && !check(k,blocks,2,blocks.size()))return false;
    if(d && !check(k,blocks,1,0))return false;
    if(blocks.size()==1 && !integral(k))return false;
    if(require_common_base && blocks.size()==1 && blocks[0].size()==1)
        return result=integral(k,(blocks[0][0]-'0')&2);
    Blocks rest(blocks.begin()+1,blocks.end());
    int q=d?m:1;
    for(auto& p:choices_for(blocks.front()))for(auto& ns:normals(q)){
        if(rest.empty()){
            if(final_product(k,p,q,ns))return result=true;
            continue;
        }
        int h=step(k,p,q,ns);
        bool ok=((m<0 || m>2) && d==1)?check(h,rest,2,rest.size()):check(h,rest,m,max(d-1,0));
        if(ok)return result=true;
    }
    return false;
}
int root_sector=-1,first_pair=-1;
bool allows_sector(int a,int b){
    return root_sector<0 || root_sector==2*(a-1)+(b-1)-(b>a);
}
int requested_blocks=-1;
map<array<int,4>,bool> tracked;
bool fixed_profile(int fine,int coarse,const Blocks& bs,int depth){
    if(bs.empty())return fine==rose;
    if(fine==rose)return true; // This entry point accepts singleton schedules only.
    if(!check(fine,bs,1,0))return false;
    if((root_sector<0 || block_id(bs)!=requested_blocks) && !check(coarse,bs,2,bs.size()))return false;
    if(!depth && (fine==coarse || coarse==rose))return check(fine,bs,2,bs.size());
    array<int,4> key{fine,coarse,block_id(bs),depth};
    if(tracked.count(key))return tracked.at(key);
    auto& answer=tracked[key];
    Blocks tail(bs.begin()+1,bs.end());
    for(const auto& p:choices_for(bs.front())){
        int q=depth?4:2;
        for(const auto& n:normals(q)){
            Normals bin=n;
            for(auto& v:bin)for(int& t:v)t%=2;
            if(block_id(bs)==requested_blocks && !allows_sector(bin[0][1]+2*bin[0][0],bin[1][1]+2*bin[1][0]))continue;
            int upper=step(coarse,p,2,bin);
            if(!check(upper,tail,2,tail.size()))continue;
            if(fixed_profile(step(fine,p,q,n),upper,tail,max(0,depth-1)))return answer=true;
        }
    }
    return false;
}

map<array<int,6>,bool> layer_results;
bool layer_check(int fine,int mid,int coarse,const Blocks& bs,int d8,int d4){
    if(bs.empty())return fine==rose;
    if(fine==rose)return true;
    if(!d4)return fixed_profile(fine,mid,bs,0);
    if(!d8 && fine==mid)return fixed_profile(mid,coarse,bs,d4);
    if(!check(fine,bs,1,0))return false;
    array<int,6> key{fine,mid,coarse,block_id(bs),d8,d4};
    if(layer_results.count(key))return layer_results.at(key);
    auto& answer=layer_results[key];
    Blocks tail(bs.begin()+1,bs.end());
    const auto& covers=parity_covers();
    for(auto& p:choices_for(bs.front()))for(auto ns:normals(4)){
        Normals binary=ns;
        for(auto& n:binary)for(auto& t:n)t%=2;
        if(block_id(bs)==requested_blocks && !allows_sector(binary[0][1]+2*binary[0][0],binary[1][1]+2*binary[1][0]))continue;
        int top=step(coarse,p,2,binary);
        if(!check(top,tail,2,tail.size()))continue;
        int middle=step(mid,p,4,ns);
        if(!fixed_profile(middle,top,tail,d4-1))continue;
        if(!d8){
            if(layer_check(step(fine,p,4,ns),middle,top,tail,0,d4-1))return answer=true;
            continue;
        }
        auto same=[](Normal a,Normal b){
            return (a[0]*b[1]-a[1]*b[0])%4==0;
        };
        for(size_t i=0;i<covers.size();i++)if(same(covers[i].normal4,ns[0]))
            for(size_t j=0;j<covers.size();j++)if(same(covers[j].normal4,ns[1])){
                if(block_id(bs)==requested_blocks && first_pair>=0 && int(12*i+j)!=first_pair)continue;
                Normals lines{Normal{(int)i,0},Normal{(int)j,0}};
                if(layer_check(step(fine,p,-1,lines),middle,top,tail,d8-1,d4-1))return answer=true;
            }
    }
    return false;
}
#include "round23_ac_disproof_dihedral_audit.hpp"
#include "round23_ac_disproof_length_audit.hpp"
#include "round23_ac_disproof_short_pairs_audit.hpp"
#include "round23_ac_disproof_prefinal_audit.hpp"
#include "round23_ac_disproof_central_trace_audit.hpp"
int main(int argc,char** argv){
    if(const char* v=getenv("AC_R23_SECTOR"))root_sector=stoi(v);
    if(const char* v=getenv("AC_R23_FIRST_PAIR"))first_pair=stoi(v);
    int limit=argc>=2?stoi(argv[1]):100;
    use_graph_cover=argc>=3 && string(argv[2])=="cover";
    rose=wordfold({encode("x"),encode("y")});
    Blocks ctrl;
    for(char c:encode("xyXyX"))ctrl.push_back(Word(1,c));
    int start=wordfold({encode("xxyyX"),encode("y")});
    if(!check(start,ctrl,2,5))throw runtime_error("basis control");
    int k=wordfold({encode("xxxYYYY"),encode("xyxYXY")});
    if(argc==4 && string(argv[3])=="q32-index"){
        for(const auto& cover:parity_covers())cout<<cover.parity<<" ";
        cout<<endl;return 0;
    }
    if(argc==5 && string(argv[3])=="central-trace"){
        replay_central(k,limit,stoi(argv[4]));return 0;
    }
    if(argc==5 && string(argv[3])=="startcore"){
        ifstream f(argv[4]);int n;if(!(f>>n) || n<=0)return 2;
        G graph(n);for(auto& row:graph)for(int& v:row)if(!(f>>v))return 2;
        int root=save(move(graph));string word;
        if(!fixed_profile(start,start,ctrl,min(5,limit)))throw runtime_error("relative height control");
        while(cin>>word){
            Blocks bs;for(char c:encode(word))bs.push_back(Word(1,c));
            requested_blocks=block_id(bs);int d=0,len=bs.size();
            while(d<=len && check(root,bs,2,d))d++;
            string outcome="+";
            if(d<=len)outcome="b"+to_string(d);
            else for(int m=1;m<=min(limit,len);m++)if(!fixed_profile(root,root,bs,m)){
                outcome="m"+to_string(m);break;
            }
            cout<<word<<" "<<outcome<<endl;
        }
        return 0;
    }
    if(argc==5 && string(argv[3])=="fibre")return verify_dihedral(k,start,limit,argv[4]);
    if(argc>=4 && string(argv[3])=="rooted"){
        int central=argc==5?stoi(argv[4]):0;
        if(central<0 || central>limit)return 2;
        auto scan=[&](int g,const Blocks& bs){
            int d=min(limit,(int)bs.size());
            return central?layer_check(g,g,g,bs,min(central,d),d):fixed_profile(g,g,bs,d);
        };
        if(!scan(start,ctrl))throw runtime_error("rooted control");
        string s,u,v;
        while(cin>>s>>u>>v){
            int h=wordfold({encode(u),encode(v)});Blocks slots;
            for(char c:encode(s))slots.push_back(Word(1,c));
            requested_blocks=block_id(slots);
            cout<<s<<" "<<(scan(h,slots)?"+":"excluded")<<endl;
        }
        return 0;
    }
    if(argc==4 && (string(argv[3])=="placement" || string(argv[3])=="place-pair")){
        require_common_base=true;results.clear();tracked.clear();
        if(!integral(wordfold({encode("xy"),encode("Xyx")}),0) ||
           integral(wordfold({encode("x"),encode("yyy")}),0))throw runtime_error("placed controls");
        string s;
        while(cin>>s){
            if(string(argv[3])=="place-pair"){
                string a,b;cin>>a>>b;
                cout<<s<<" "<<(integral(wordfold({encode(a),encode(b)}),(encode(s)[0]-'0')&2)?"+":"excluded")<<endl;
            }else{
                Blocks slots;for(char c:encode(s))slots.push_back(Word(1,c));
                requested_blocks=block_id(slots);
                cout<<s<<" "<<(fixed_profile(k,k,slots,limit)?"+":"excluded")<<endl;
            }
        }
        return 0;
    }
    if((argc==4 || argc==5) && (string(argv[3])=="one-primitive" || string(argv[3])=="axis-tail")){
        any_primitive_mode=string(argv[3])=="one-primitive";
        incidence.clear();
        int test=wordfold({encode("x"),encode("yyy")});
        if(any_primitive_mode && (!integral(test) || integral(k)))throw runtime_error("primitive controls");
        if(!any_primitive_mode && (!axis_completion_possible(test,2) || axis_completion_possible(k,0)))
            throw runtime_error("adjoined-axis controls");
        string in;
        while(cin>>in){
            Word w=encode(in);
            if(!any_primitive_mode){test_tail_axis=(w.back()-'0')&2;w.pop_back();preterminal.clear();central_endpoints.clear();}
            endpoint_root=w;int extra=argc==5?stoi(argv[4]):0;
            bool ok=intrinsic_before(k,w,min((int)w.size(),limit),extra);
            cout<<in<<" "<<(ok?"+":"excluded")<<endl;
        }
        return 0;
    }
    if(argc==4 && string(argv[3])=="prefinal"){
        if(integral(wordfold({encode("x"),encode("yyy")})) ||
           !primitive_after(start,encode("xyXy"),min(4,limit),4))throw runtime_error("prefinal controls");
        string s;
        while(cin>>s)
            cout<<s<<" "<<(primitive_after(k,encode(s),min((int)s.size(),limit),s.size())?"+":"excluded")<<endl;
        return 0;
    }
    if(argc==5 && (string(argv[3])=="split-switch" || string(argv[3])=="linked-switch")){
        connect_exact=string(argv[3])=="linked-switch";
        needs_short_pair=true;int bound=stoi(argv[4]);
        if(!selected_switches(start,encode("xyXyX"),0,min(5,limit),16,connect_exact?start:-1))throw runtime_error("short-pair control");
        reject_early_marks=true;string word;
        while(cin>>word){
            limited.clear();marked_switches.clear();
            cout<<word<<" "<<(selected_switches(k,encode(word),0,limit,bound,connect_exact?k:-1)?"+":"excluded")<<endl;
        }
        return 0;
    }
    if(argc==5 && (string(argv[3])=="switch" || string(argv[3])=="switch-slope")){
        needs_short_pair=string(argv[3])=="switch-slope";
        if(!short_marking(start,encode("xyXyX"),0,min(5,limit),16))throw runtime_error("bounded control");
        string word;
        while(cin>>word){
            limited.clear();
            cout<<word<<" "<<(short_marking(k,encode(word),0,limit,stoi(argv[4]))?"+":"excluded")<<endl;
        }
        return 0;
    }
    if(argc==4 && (string(argv[3])=="trace" || string(argv[3])=="trace-root")){
        string s;int count;
        while(cin>>s>>count){
            int cur=k;
            if(string(argv[3])=="trace-root"){
                string a,b;if(!(cin>>a>>b))return 2;
                cur=wordfold({encode(a),encode(b)});
            }
            if(count<1 || count>(int)s.size())throw runtime_error("bad trace length");
            for(int j=0;j<count;j++){
                int q,a,b,d,e,n;
                if(!(cin>>q>>a>>b>>d>>e>>n))return 2;
                if(q!=(j<limit?4:2) || gcd(abs(a*e-b*d),q)!=1)throw runtime_error("invalid trace voltages");
                if(j+1==(int)s.size() && !integral(cur))throw runtime_error("missing prefinal primitive pair");
                Pair p{"",encode(s.substr(j,1))};
                cur=step(cur,p,q,Normals{Normal{a,b},Normal{d,e}});
                if((int)groups[cur].size()!=n)throw runtime_error("trace vertex count");
            }
            if(cur!=rose)throw runtime_error("trace endpoint");
            cout<<s<<" verified"<<endl;
        }
        return 0;
    }
    string s,mask;int m;
    set<int> controlled{2};
    while(cin>>s>>mask>>m){
        if(controlled.insert(m).second && !check(start,ctrl,m,5))throw runtime_error("modular control");
        Word w=encode(s);
        Blocks bs{w.substr(0,1)};
        for(size_t i=1;i<w.size();i++){
            if(mask[i-1]=='1')bs.push_back({});
            bs.back()+=w[i];
        }
        if(argc==5 && string(argv[3])=="layers"){
            int small=stoi(argv[4]);
            if(small<0 || small>limit || limit>(int)bs.size())return 2;
            if(!layer_check(start,start,start,ctrl,min(5,small),min(5,limit)))
                throw runtime_error("paired-cover control");
            requested_blocks=block_id(bs);
            cout<<s<<" "<<(layer_check(k,k,k,bs,small,limit)?"+":"excluded")<<endl;
            continue;
        }
        if(argc>3 && string(argv[3])=="tracked"){
            if(!fixed_profile(start,start,ctrl,min(limit,5)))throw runtime_error("tracked control");
            requested_blocks=block_id(bs);
            cout<<s<<" "<<(fixed_profile(k,k,bs,limit)?"+":"excluded")<<endl;
            continue;
        }
        if(argc>3 && string(argv[3])=="fixed"){
            cout<<s<<" "<<(check(k,bs,m,min(limit,(int)bs.size()))?"+":"excluded")<<endl;
            continue;
        }
        int d=m==2?0:1;
        int maximum=min(limit,(int)bs.size());
        while(d<=maximum && check(k,bs,m,d))d++;
        cout<<s<<" "<<mask<<" "<<m<<" "<<(d>maximum?"+":to_string(d))<<"\n";
        if(graph_bytes>128ULL*1024*1024 || results.size()>500000){
            G base=groups[k],control=groups[start];
            numbers.clear();groups.clear();bases.clear();kernels.clear();
            axis_possible.clear();
            transported.clear();final_products.clear();incidence.clear();results.clear();block_ids.clear();tracked.clear();graph_bytes=0;
            rose=wordfold({encode("x"),encode("y")});k=save(base);start=save(control);
        }
    }
}
