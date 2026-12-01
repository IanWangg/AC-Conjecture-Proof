// Independent exact free-word endpoint balls. Only rows of the fixed ball are interned.
#include <algorithm>
#include <cctype>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>
using Word = std::string;
using Index = uint32_t;
using Key = uint64_t;
char opposite(char c) { return std::islower(c) ? std::toupper(c) : std::tolower(c); }
Word inverse(Word v) {
    std::reverse(v.begin(), v.end());
    for (auto& c : v) c = opposite(c);
    return v;
}
Word product(Word v, const Word& donor) {
    for (char c : donor) {
        if (!v.empty() && v.back() == opposite(c)) v.pop_back();
        else v.push_back(c);
    }
    return v;
}
template<class F> bool changes(const Word& a, const Word& b, F visit) {
    if (visit(inverse(a),b) || visit(product(a,b),b) || visit(product(a,inverse(b)),b)) return true;
    for (char c : Word("xXyY"))
        if (visit(product(Word(1,c),product(a,Word(1,opposite(c)))),b)) return true;
    return false;
}
Key pair_key(Index x, Index y) {
    return (Key(std::min(x,y))<<32) | std::max(x,y);
}
class Ball {
    std::unordered_map<Word,Index> index;
    std::vector<const Word*> rows;
    std::unordered_map<Key,uint8_t> depth;
    Index intern(const Word& w) {
        auto [it,fresh] = index.emplace(w,rows.size());
        if (fresh) rows.push_back(&it->first);
        return it->second;
    }
public:
    Ball(const Word& a, const Word& b) {
        auto initial = pair_key(intern(a),intern(b));
        depth.emplace(initial,0);
        std::vector<Key> layer{initial};
        for (int k=1;k<=7;k++) {
            std::vector<Key> next;
            auto record = [&](const Word& u,const Word& v) {
                auto p=pair_key(intern(u),intern(v));
                if (depth.emplace(p,k).second) next.push_back(p);
                return false;
            };
            for (Key p : layer) {
                const Word& u=*rows[Index(p>>32)];
                const Word& v=*rows[Index(p)];
                changes(u,v,record);
                changes(v,u,record);
            }
            layer.swap(next);
        }
    }
    bool accepts(const Word& u, const Word& v, int budget) const {
        if (budget<0||budget>9) throw std::runtime_error("bad outside budget");
        auto x=index.find(u),y=index.find(v);
        if (x!=index.end() && y!=index.end()) {
            auto it=depth.find(pair_key(x->second,y->second));
            if (it!=depth.end() && it->second<=budget) return true;
        }
        if (budget<=7) return false;
        auto back=[&](const Word& a,const Word& b) {return accepts(a,b,budget-1);};
        return changes(u,v,back)||changes(v,u,back);
    }
    size_t size() const {return depth.size();}
};
int main(int argc,char** argv) {
    if(argc!=4)return 1;
    Ball ball(argv[1],argv[2]);
    std::ifstream in(argv[3]);
    if(!in)throw std::runtime_error("missing queries");
    int n; Word a,b; size_t tested=0,hits=0;
    while(in>>n>>a>>b) {tested++; hits+=ball.accepts(a,b,n);}
    std::cout<<"{\"ball_seven\":"<<ball.size()<<",\"queries\":"<<tested<<",\"hits\":"<<hits<<"}\n";
}
