// Independently regenerate all centralizer phases and compare unbased labelled core graphs.
#define ROUND22_ORBIT_LIBRARY
#include "round22_ak3_orbit_check.cpp"
using WordsV=vector<string>;
string invw(string s){reverse(s.begin(),s.end());for(char& c:s)c^=32;return s;}
string fr(const string& s){string r;for(char c:s){if(!r.empty() && r.back()==(c^32))r.pop_back();else r+=c;}return r;}
pair<string,string> stripw(string w){w=fr(w);size_t k=0;while(2*k+1<w.size() && w[k]==(w[w.size()-k-1]^32))++k;return {w.substr(0,k),w.substr(k,w.size()-2*k)};}
string rotw(const string& w,size_t j){return w.substr(j)+w.substr(0,j);}
string nc(string w){auto z=stripw(w).second;auto b=z;for(size_t j=1;j<z.size();++j)b=min(b,rotw(z,j));return b;}
string key(const WordsV& terms){
    Loops h(terms,false);vector<bool> alive(h.n,true);
    for(;;){bool changed=false;for(int i=0;i<h.n;++i)if(alive[i]){int degree=0;for(char c:string("xXyY")){auto it=h.move.find({i,c});if(it!=h.move.end() && alive[it->second.first])++degree;}
        if(degree<=1){alive[i]=false;changed=true;}}if(!changed)break;}
    vector<pair<string,vector<int>>> marks;
    for(auto& t:terms){auto [p,u]=stripw(t);int at=0;for(char c:p)at=h.move.at({at,c}).first;string label=nc(u);vector<int> pre;
        for(size_t j=0;j<u.size();++j){if(rotw(u,j)==label)pre.push_back(at);at=h.move.at({at,u[j]}).first;}
        marks.emplace_back(label,pre);}
    string result;
    for(int root=0;root<h.n;++root)if(alive[root]){
        vector<int> todo{root},id(h.n,-1);id[root]=0;ostringstream out;
        for(size_t k=0;k<todo.size();++k)for(char c:string("xXyY")){
            auto it=h.move.find({todo[k],c});if(it==h.move.end() || !alive[it->second.first]){out<<"-,";continue;}
            int v=it->second.first;if(id[v]<0){id[v]=todo.size();todo.push_back(v);}out<<id[v]<<',';
        }
        vector<string> data;for(auto& [lab,at]:marks){vector<int> ix;for(int v:at)ix.push_back(id.at(v));sort(ix.begin(),ix.end());
            string s=lab;for(int a:ix)s+=":"+to_string(a);data.push_back(s);}
        sort(data.begin(),data.end());for(auto& s:data)out<<'|'<<s;
        if(result.empty() || out.str()<result)result=out.str();
    }return result;
}
vector<WordsV> remainder_at(const WordsV& words,const WordsV& bases,const string& raw,const string& prefix){
    vector<WordsV> answer;auto [d,r]=stripw(raw);
    for(size_t j=0;j<words.size();++j)if(words[j]==nc(raw)){
        auto [e,t]=stripw(bases[j]);size_t turn=(t+t).find(r);if(turn>=t.size())throw logic_error("return orientation");
        string conj=fr(d+invw(t.substr(0,turn))+invw(e));
        size_t length=1;while(length<=r.size() && (r.size()%length || rotw(r,length)!=r))++length;
        string root=fr(d+r.substr(0,length)+invw(d));
        for(size_t phase=0;phase<r.size()/length;++phase){WordsV rest;string g=fr(prefix+conj);
            for(size_t k=0;k<bases.size();++k)if(k!=j)rest.push_back(fr(g+bases[k]+invw(g)));
            answer.push_back(std::move(rest));conj=fr(root+conj);
        }
    }return answer;
}
int main(){
    string line;while(getline(cin,line)){istringstream in(line);size_t b;in>>b;WordsV ws(b);for(auto& s:ws)in>>s;
        int np;in>>np;set<string> parent,got;
        for(int j=0;j<np;++j){WordsV terms(b);for(auto& s:terms)in>>s;parent.insert(key(terms));}
        if(b==2){got.insert(key({ws[0],invw(ws[0])}));}
        int num;in>>num;for(int e=0;e<num;++e){
            int i,p,j,q,count;in>>i>>p>>j>>q>>count;auto a=rotw(ws[i],(p+1)%ws[i].size()),v=rotw(ws[j],q);
            auto [s,uv]=stripw(a+v);auto M=nc(uv);if(M.empty()){if(count)throw logic_error("empty seam");continue;}
            WordsV child;for(size_t t=0;t<b;++t)if(int(t)!=i && int(t)!=j)child.push_back(ws[t]);child.push_back(M);sort(child.begin(),child.end());
            for(int k=0;k<count;++k){WordsV terms(child.size());for(auto& r:terms)in>>r;
                for(size_t t=0;t<terms.size();++t)if(child[t]==M){
                    auto [stem,cy]=stripw(terms[t]);size_t shift=(uv+uv).find(cy);if(shift>=uv.size())throw logic_error("seam class");
                    string conjugator=fr(stem+invw(uv.substr(0,shift))+invw(s));size_t len=1;
                    for(;len<=cy.size();++len)if(cy.size()%len==0 && rotw(cy,len)==cy)break;
                    string root=fr(stem+cy.substr(0,len)+invw(stem));
                    for(size_t turn=0;turn<cy.size()/len;++turn){
                        WordsV next=terms;next.erase(next.begin()+t);
                        next.push_back(fr(conjugator+a+invw(conjugator)));next.push_back(fr(conjugator+v+invw(conjugator)));
                        got.insert(key(next));conjugator=fr(root+conjugator);
                    }
                }
            }
        }
        if(in.rdbuf()->in_avail()>0){string marker;int total;in>>marker>>total;if(marker=="I"){
                for(int q=0;q<total;++q){WordsV source(b);for(auto& word:source){in>>word;word=invw(word);}got.insert(key(source));}
                total=0;
            }else if(marker!="R")throw logic_error("return marker");
            for(int k=0;k<total;++k){int index,pos,offset,mask,nl,nr;in>>index>>pos>>offset>>mask>>nl>>nr;
                auto r=rotw(ws[index],pos);auto u=r.substr(1,offset-1),v=r.substr(offset+1);WordsV left,right;int bit=0;
                for(size_t p=0;p<b;++p)if(int(p)!=index){((mask>>bit)&1?left:right).push_back(ws[p]);++bit;}
                left.push_back(nc(u));right.push_back(nc(v));sort(left.begin(),left.end());sort(right.begin(),right.end());
                vector<WordsV> L,R;
                for(int side:{0,1}){auto& words=side?right:left;auto& target=side?R:L;
                    for(int z=0;z<(side?nr:nl);++z){WordsV terms(words.size());for(string& a:terms)in>>a;
                        auto add=remainder_at(words,terms,side?v:u,side?"":r.substr(0,1));target.insert(target.end(),add.begin(),add.end());}}
                for(auto& a:L)for(auto& d:R){WordsV next=a;next.insert(next.end(),d.begin(),d.end());next.push_back(r);got.insert(key(next));}
            }
        }
        if(!in || got!=parent)throw logic_error("incomplete marked subgroup list");
        cout<<got.size()<<endl;
    }
}
