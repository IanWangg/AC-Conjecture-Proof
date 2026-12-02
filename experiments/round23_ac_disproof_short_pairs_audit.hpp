// Assemble every reduced loop from two paths of equal or adjacent lengths.
struct HalfWord{Word text;int x,y;};
map<int,bool> singleton_answers;
bool ambient_primitive_in(int h){
    any_primitive_mode=true;incidence.swap(singleton_answers);
    bool pass=integral(h);
    incidence.swap(singleton_answers);any_primitive_mode=false;return pass;
}
map<pair<int,int>,pair<bool,set<int>>> pairgroups;
const pair<bool,set<int>>& possible_small_groups(int k,int maxlen){
    auto key=make_pair(k,maxlen);
    if(pairgroups.count(key))return pairgroups.at(key);
    const auto& graph=groups[k];
    map<int,vector<HalfWord>> prev{{0,{{"",0,0}}}};vector<HalfWord> loops;
    for(int d=1;d<=(maxlen+1)/2;d++){
        map<int,vector<HalfWord>> next;
        for(auto& [i,words]:prev)for(auto& p:words)for(int c=0;c<4;c++){
            int j=graph[i][c];if(j<0 || (!p.text.empty() && (p.text.back()^1)=='0'+c))continue;
            next[j].push_back({p.text+char('0'+c),p.x+(c==0)-(c==1),p.y+(c==2)-(c==3)});
        }
        for(auto& [i,front]:next)for(auto& a:front){
            for(int parity=0;parity<2;parity++){
                if(!parity && 2*d>maxlen)continue;
                const auto& endings=parity?prev[i]:front;
                for(const auto& b:endings){
                    if(!b.text.empty() && a.text.back()==b.text.back())continue;
                    int x=a.x-b.x,y=a.y-b.y;
                    if(x<0 || (!x && y<=0) || gcd(abs(x),abs(y))!=1)continue;
                    loops.push_back({a.text+inv(b.text),x,y});
                    if(loops.size()>24)return pairgroups[key]={false,{k}};
                }
            }
        }
        prev=move(next);
    }
    auto& [exact,result]=pairgroups[key];exact=true;
    for(const auto& a:loops)for(const auto& b:loops)
        if(a.text<b.text && abs(a.x*b.y-a.y*b.x)==1)result.insert(wordfold({a.text,b.text}));
    return pairgroups.at(key);
}
bool reject_early_marks=false;
#include "round23_ac_disproof_phase_link_audit.hpp"
bool connect_exact=false;
map<array<int,4>,bool> marked_switches;
bool selected_switches(int k,const Word& w,int pos,int high,int bound,int prior=-1){
    if(pos==(int)w.size())return k==rose;
    bool at_switch=pos && ((w[pos]^w[pos-1])&2);
    if(!pos || at_switch)k=short_chords(k,bound);
    array<int,4> key{k,pos,high,prior};
    if(marked_switches.count(key))return marked_switches.at(key);
    auto& answer=marked_switches[key];
    if(!short_marking(k,w,pos,high,bound))return false;
    auto options=at_switch?possible_small_groups(k,bound):make_pair(false,set<int>{k});
    for(int h:options.second){
        int next_prior=prior;
        if(connect_exact && at_switch){
            int j=pos-1;
            while(j>0 && !((w[j-1]^w[pos-1])&2))j--;
            if(options.first && prior>=0 && !compatible_run(prior,h,w.substr(j,pos-j)))continue;
            next_prior=options.first?h:-1;
        }
        if(options.first && reject_early_marks && (h==rose ||
           (pos<=5 && ambient_primitive_in(h)) || (pos<=7 && integral(h))))continue;
        if(h==rose)return answer=true;
        if(!short_marking(h,w,pos,high,bound))continue;
        Pair stems{"",w.substr(pos,1)};int m=high?4:2;
        for(const auto& ns:normals(m)){
            int child=step(h,stems,m,ns);
            if(selected_switches(child,w,pos+1,max(0,high-1),bound,next_prior))return answer=true;
        }
    }
    return false;
}
