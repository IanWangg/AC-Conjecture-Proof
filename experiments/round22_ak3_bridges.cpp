// Bounded prefix bridges followed by a conjugator-unrestricted suffix.
#define ROUND22_CONTRACT_LIBRARY
#include "round22_ak3_contract.cpp"
#define ROUND22_SPLIT_LIBRARY
#include "round22_ak3_split.cpp"
struct PrefixSearch{
    string mode,signs,target;int first,cap;
    bool independent;
    std::array<uint64_t,6> tested{},positive{};
    std::vector<string> prefix;
    std::unordered_map<string,bool> cache;
    string suffix_proof;
    int receiver(size_t step)const{return mode[std::min(step,mode.size()-1)]=='A'?first:1-first;}
    Words suffix(std::array<string,2> rows,size_t step)const{
        std::array<Words,2> terms{{{rows[0]},{rows[1]}}};int i=0;
        for(size_t j=step;j<signs.size();++j){
            i=receiver(j);auto extra=terms[1-i];
            if(signs[j]=='-'){std::reverse(extra.begin(),extra.end());for(auto& w:extra)w=inverse(w);}
            terms[i].insert(terms[i].end(),extra.begin(),extra.end());
        }
        terms[i].push_back(target);return terms[i];
    }
    bool feasible(const Words& eq){
        auto w=eq;std::sort(w.begin(),w.end());string key;for(auto& a:w)key+=a+" ";
        auto it=cache.find(key);if(it!=cache.end())return it->second;
        bool hit=independent?!Contract().solve(w).empty():Solver().solve(w);
        if(cache.size()<100000)cache.emplace(key,hit);
        return hit;
    }
    bool walk(std::array<string,2> rows,size_t step){
        if(step){
            ++tested[step];auto eq=suffix(rows,step);
            if(!feasible(eq))return false;
            ++positive[step];bool fixed=true;
            for(size_t j=step+1;j<signs.size();++j)if(receiver(j)!=receiver(step))fixed=false;
            if(fixed){
                auto proof=Contract().solve(eq);if(proof.empty())throw std::logic_error("inconsistent terminal verdict");
                suffix_proof="{\"rows\":"+json_array({rows[0],rows[1]})+",\"boundary\":"+json_array(eq)+",\"tree\":"+proof+"}";return true;
            }
        }
        int i=receiver(step);string a=rows[i],b=signs[step]=='+'?rows[1-i]:inverse(rows[1-i]);
        std::set<string> seen;
        auto try_bridge=[&](const string& bridge){
            for(size_t p=0;p<a.size();++p)for(size_t q=0;q<b.size();++q){
                auto left=rotate(a,p),right=rotate(b,q);
                string merged;
                if(bridge.empty())merged=canonical(product(left,right));
                else{
                    if(left.back()==invert(bridge.front()) || bridge.back()==invert(right.front()) ||
                       right.back()==bridge.back() || left.front()==bridge.front())continue;
                    merged=canonical(left+bridge+right+inverse(bridge));
                }
                if(!seen.insert(merged).second)continue;
                auto next=rows;next[i]=merged;
                prefix.push_back("{\"slot\":"+std::to_string(i)+",\"sign\":"+std::to_string(signs[step]=='+'?1:-1)+",\"split\":"+triple({left,right,bridge})+",\"row\":\""+merged+"\"}");
                if(walk(next,step+1))return true;prefix.pop_back();
            }
            return false;
        };
        std::vector<string> tier{""};
        for(int d=0;d<=cap;++d){
            std::vector<string> next;
            for(auto& g:tier){
                if(try_bridge(g))return true;
                if(d<cap)for(char c:string("xyXY"))if(g.empty() || c!=invert(g.back()))next.push_back(g+c);
            }
            tier.swap(next);
        }
        return false;
    }
};
int main(int argc,char** argv){
    if(argc!=3)return 1;
    string a,b,p,m,s;int f;
    while(std::cin>>a>>b>>p>>m>>f>>s){
        PrefixSearch scan;scan.mode=m;scan.signs=s;scan.target=inverse(p);scan.first=f;
        scan.cap=std::stoi(argv[1]);scan.independent=string(argv[2])=="contract";
        bool hit=scan.walk({canonical(a),canonical(b)},0);
        std::cout<<"{\"hit\":"<<(hit?"true":"false")<<",\"tested\":[";
        for(size_t j=1;j<s.size();++j){if(j>1)std::cout<<',';std::cout<<scan.tested[j];}
        std::cout<<"],\"positive_suffix\":[";
        for(size_t j=1;j<s.size();++j){if(j>1)std::cout<<',';std::cout<<scan.positive[j];}
        std::cout<<"]";
        if(hit){
            std::cout<<",\"prefix\":[";for(size_t j=0;j<scan.prefix.size();++j){if(j)std::cout<<',';std::cout<<scan.prefix[j];}
            std::cout<<"],\"suffix\":"<<scan.suffix_proof;
        }
        std::cout<<"}"<<std::endl;
    }
}
