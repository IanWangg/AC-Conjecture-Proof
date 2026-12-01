// Split two phase-aligned satellite bridges into two equal copies and an excess tail.
#define switch_sweep_library
#include "round23_ak3_switch_sweep.cpp"
struct Parallel:Sweep{
 // Split the shared word by the terminal tuple of all root companions of a double exit.
 struct Spec{Chart g;vector<int> ends;};
 vector<Spec> anchored(Chart const& root,Arm const& a,Arm const& b,vector<int> const& points){
    string w=a.l+rev(a.r);int nword=w.size(),wild=a.l.size();
    using State=pair<int,vector<int>>;vector<State> states{{0,points}};map<State,int> ix{{states[0],0}};
    vector<vector<pair<int,int>>> edges;vector<vector<int>> back(1);vector<int> goals;
    for(size_t j=0;j<states.size();++j){auto [pos,pts]=states[j];edges.emplace_back();
        if(pos==nword){goals.push_back(j);continue;}
        for(int c=0;c<4;++c){
            vector<vector<int>> candidates(1);
            for(int u:pts){
                vector<vector<int>> next;for(auto const& init:candidates)for(auto const& e:root.g[u].next[c]){
                    auto row=init;row.push_back(e.to);next.push_back(move(row));
                }
                candidates=move(next);if(candidates.size()>2000 || states.size()>4000){
                    Chart loose=root;loose.extend(a,1);loose.extend(b,2);return {{move(loose),{}}};}
            }
            for(auto const& next:candidates)
            for(int advance:{0,1}){
                if(advance ? c!=letter(w[pos]) : pos!=wild)continue;
                State key={pos+advance,next};auto [it,fresh]=ix.emplace(key,states.size());
                if(fresh){states.push_back(key);back.emplace_back();}int v=it->second;
                edges[j].emplace_back(c,v);back[v].push_back(j);
            }
        }
    }
    vector<Spec> out;for(int end:goals){
        Chart g=root;vector<int> keep{end};vector<bool> known(states.size());known[end]=true;
        for(size_t j=0;j<keep.size();++j)for(int v:back[keep[j]])if(!known[v]){known[v]=true;keep.push_back(v);}
        for(int arm:{0,1}){
            Arm const& E=arm?b:a;int tag=arm+1;vector<Pair> names(states.size());
            for(int v:keep){
                int pos=states[v].first;
                if(!v)names[v]={E.a,E.a};else if(v==end)names[v]={E.b,E.b};
                else{int site=pos==wild?-1:g.ids+pos;names[v]={g.add(site,tag),g.add(site,-tag)};}
            }g.ids+=nword;
            for(int v:keep)for(auto [c,z]:edges[v])if(known[z]){
                g.g[names[v].first].next[c].push_back({names[z].first,tag});
                g.g[names[z].second].next[c^1].push_back({names[v].second,-tag});}
        }
        out.push_back({move(g),states[end].second});
    }return out;
 }



 bool compatible(string x,string y){return x.compare(0,min(x.size(),y.size()),y,0,min(x.size(),y.size()))==0;}
 bool double_y(T3 y){int count=0;for(int v:y)count+=comp[v]!=0;return count==2;}
 unsigned geometry(vector<Arm> const& ar,unsigned flag){
    vector<int> sat;int root=-1;for(int j=0;j<int(ar.size());++j)if(comp[ar[j].a])sat.push_back(j);else root=j;
    if(sat.size()!=2)return flag;
    for(int j:sat)if(ar[j].r==".")return flag;
    // These calls process uniform prefixes; otherwise a short-small bridge could end before the longer known prefix.
    if(ar[sat[0]].l.size()!=ar[sat[1]].l.size())return flag;
    if(ar[sat[0]].l!=ar[sat[1]].l)return 0;
    for(auto& row:rows)for(int k:row)if(double_y(ys[k])){
        auto t=ys[k];int u=-1,v=-1;
        for(int h:t){if(comp[h]==comp[ar[sat[0]].a])u=h;if(comp[h]==comp[ar[sat[1]].a])v=h;}
        int prev=-1;while(u!=ar[sat[0]].a){
            int c=0;while(c<4&&(c==prev||base[u].next[c].empty()))++c;
            if(c==4||base[v].next[c].empty())throw logic_error("unequal satellite laps");
            u=base[u].next[c][0].to;v=base[v].next[c][0].to;prev=c^1;
        }
        if(v!=ar[sat[1]].a)return 0;
        goto aligned;
    }aligned:
    vector<int> ids;for(int i=0;i<int(rows.size());++i){
        bool dbl=false;for(int k:rows[i])dbl|=double_y(ys[k]);if(dbl&&(sign[i]&flag))ids.push_back(i);}
    Chart seed;seed.g=base;if(root>=0)seed.add(n,0);int split=seed.add(seed.g.size(),0);seed.ids=seed.g.size();
    vector<Chart> roots;if(root<0)roots.push_back(seed);else if(ar[root].r=="."){
        Chart C=seed;int v=ar[root].a;string w=ar[root].l;for(size_t j=0;j<w.size();++j){
            int u=j+1==w.size()?ar[root].b:C.add(C.ids++,0);int c=letter(w[j]);
            C.g[v].next[c].push_back({u,0});C.g[u].next[c^1].push_back({v,0});v=u;
        }roots.push_back(move(C));
    }else{
        auto& a=ar[root];for(auto const& S:rootopt[{a.a,letter(a.l[0])}]){
            if(a.r=="."){Chart C=seed;C.extend(a,3);roots.push_back(move(C));break;}
            for(auto C:root_models(seed,a,2,S,true))roots.push_back(move(C));}}
    map<vector<int>,vector<int>> groups;vector<vector<int>> doublepts(ys.size());
    vector<vector<int>> needs(ys.size());
    for(int k=0;k<int(ys.size());++k){
        for(int j:sat){
            bool uses=false;for(int v:ys[k])uses|=comp[v]==comp[ar[j].a];
            if(uses)for(int v:phased(ar[j].a,ys[k]))if(comp[v]==0){needs[k].push_back(v);if(double_y(ys[k]))doublepts[k].push_back(v);}
        }
    }
    for(int id:ids){set<int> c;for(int k:rows[id])c.insert(needs[k].begin(),needs[k].end());groups[{c.begin(),c.end()}].push_back(id);}
    unsigned live=0;
    for(int h=0;h<2;++h){Arm sm=ar[sat[h]],big=ar[sat[1-h]];int B=big.b;sync1=1;sync2=2;
        auto branch=[&](string suffix,string tail,string tailEnd,bool noTail){
            if(!compatible(sm.r,suffix))return;
            if(root>=0 && !noTail) {
                auto const& arm=ar[root];string fromHub=arm.r=="."?rev(arm.l):arm.r;
                if(!compatible(tail,fromHub))return;
            }
            string q=sm.r.size()>=suffix.size()?sm.r:suffix;
            Arm left{sm.a,sm.b,sm.l,q},copy{big.a,noTail?B:split,sm.l,q};
            if(noTail&&B==sm.b)return;
            for(auto const& initial:roots){
                Chart working=initial;working.extend(left,1);working.extend(copy,2);
                if(!noTail)working.extend({split,B,tail,tailEnd},4);
                auto ok=sites(working);Chart remote=initial;
                Arm residue{split,B,tail,tailEnd};if(!noTail)remote.extend(residue,4);
                for(auto const& [starts,alts]:groups){
                    vector<int> pending;for(int id:alts){auto const& z=rows[id];if((sign[id]&flag&~live)&&ok[z[0]]&&ok[z[1]]&&ok[z[2]])pending.push_back(id);}
                    if(pending.empty())continue;
                    if(starts.empty()){live|=mask(pending);continue;}
                    NFA lang;if(!starts_language(remote,starts,sm.l,-100,lang)){live|=mask(pending);continue;}
                    DFA spelling=convert(lang,0);Chart limited=remote;
                    if(!add(limited,left,0,spelling,false)||!add(limited,copy,1,spelling,false))continue;
                    auto possible=reduce_rows(limited,pending,flag&~live);
                    map<vector<int>,vector<int>> bundles;for(int id:possible){
                        set<int> zs;for(int k:rows[id])zs.insert(doublepts[k].begin(),doublepts[k].end());
                        bundles[{zs.begin(),zs.end()}].push_back(id);}
                    for(auto const& [zs,rs]:bundles){
                        if(!(mask(rs)&flag&~live))continue;
                        for(auto& spec:anchored(initial,left,copy,zs)){
                            Chart fixed=spec.g;if(!noTail)fixed.extend(residue,4);auto rows2=reduce_rows(fixed,rs,flag&~live);
                            if(noTail){live|=mask(rows2);continue;}
                            if(rows2.empty())continue;
                            // During T every double exit has one companion at sm.b and
                            // a third at its fixed endpoint of S. None can read T in reverse.
                            set<int> terminal(spec.ends.begin(),spec.ends.end());terminal.insert(sm.b);
                            vector<int> ts(terminal.begin(),terminal.end());NFA M;
                            if(!starts_language(spec.g,ts,tail,-100,M)){live|=mask(rows2);continue;}
                            if(!add(spec.g,residue,3,convert(M,0),false))continue;
                            live|=mask(reduce_rows(spec.g,rows2,flag&~live));if(live==flag)return;
                        }
                    }
                }
            }
        };
        for(size_t t=0;t<=big.r.size()&&live!=flag;++t){
            string T=rev(big.r.substr(0,t));
            if(t&&T.front()==sm.r.front())continue;
            branch(big.r.substr(t),T,".",t==0);
        }
        if(live!=flag && root>=0){
            auto const& arm=ar[root];string fromHub=arm.r=="."?rev(arm.l):arm.r;
            if(fromHub.front()!=sm.r[0]){
                // In the long-tail branch, T ends in reverse(big.r). List every
                // short overlap of this suffix with the compulsory root prefix.
                for(size_t gap=1;gap<fromHub.size();++gap){
                    string word=fromHub.substr(0,gap)+rev(big.r);
                    if(compatible(word,fromHub))branch("",word,".",false);
                }
                branch("",fromHub,big.r,false);
            }
        }else if(live!=flag)for(char c:string("xXyY"))if(c!=sm.r[0])branch("",string(1,c),big.r,false);
    }sync1=-1;sync2=-1;return live;
 }
};
int main(int argc,char** argv){
 if(argc<2||argc>3||(argc==3&&stoi(argv[2])!=6))return 2;Parallel s;s.bound=1100;s.cap=2;s.read();s.init();ifstream f(argv[1]);string line;
 while(getline(f,line)){istringstream words(line);unsigned b;words>>b;vector<Arm> a;Arm r;while(words>>r.a>>r.b>>r.l>>r.r)a.push_back(r);
 cout<<s.geometry(a,b)<<line.substr(line.find(' '))<<endl;}
}
