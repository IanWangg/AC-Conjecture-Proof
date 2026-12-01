#define AC_ROUND19_PAIRING_LIBRARY
#include "round19_ak3_three_products_controls.cpp"
#define ROUND22_SPLIT_LIBRARY
#include "round22_ak3_split.cpp"
#define ROUND22_R19_IMPORTED
#define ROUND22_CONTRACT_LIBRARY
#include "round22_ak3_contract.cpp"
bool monogon_planar(const Words& words) {
    string labels;
    std::vector<size_t> rotation, vertex;
    for (size_t v = 0; v < words.size(); ++v) {
        const size_t offset = labels.size(), width = words[v].size();
        labels += words[v];
        for (size_t j = 0; j < width; ++j) {
            rotation.push_back(offset + (j+1)%width);
            vertex.push_back(v);
        }
    }
    const size_t open = labels.size();
    std::vector<size_t> mates(open,open);
    const auto search = [&](auto&& search) -> bool {
        const auto first = std::find(mates.begin(),mates.end(),open) - mates.begin();
        if (size_t(first) == open) {
            std::vector<size_t> components(words.size());
            std::iota(components.begin(),components.end(),0);
            for (size_t i = 0; i < mates.size(); ++i) {
                const auto a = components[vertex[i]], b = components[vertex[mates[i]]];
                for (auto& v : components) if (v == b) v = a;
            }
            std::sort(components.begin(),components.end());
            const auto connected = std::unique(components.begin(),components.end()) - components.begin();
            std::vector<bool> visited(labels.size());
            size_t faces = 0;
            for (size_t i = 0; i < labels.size(); ++i) {
                if (visited[i]) continue;
                ++faces;
                for (auto j = i; !visited[j]; j = rotation[mates[j]]) visited[j] = true;
            }
            return 2*size_t(connected) + labels.size()/2 == words.size() + faces;
        }
        bool used_monogon=false;
        for (size_t j = first+1; j < mates.size(); ++j) {
            if (mates[j] != open || labels[j] != invert(labels[first])) continue;
            if(words[vertex[j]].size()==1){
                if(used_monogon)continue;
                used_monogon=true;
            }
            mates[first] = j;
            mates[j] = first;
            if (search(search)) return true;
            mates[first] = mates[j] = open;
        }
        return false;
    };
    return search(search);
}


int main(int argc,char** argv){
    if(argc==2 && std::string(argv[1])=="--stdin"){
        string line;while(std::getline(std::cin,line)){
            std::istringstream in(line);Words w;string u;while(in>>u)w.push_back(u);
            std::cout<<monogon_planar(w)<<std::endl;
        }return 0;
    }
    std::mt19937 rng(2222);
    std::cout<<"[";
    bool comma=false;
    for(int width:{8,9,10,11,12,13,14}){
        int yes=0,no=0;
        for(int trial=0;trial<500;++trial){
            Words w;
            int n=width+int(rng()%5);
            if(n%2)++n;
            string letters;
            for(int i=0;i<n/2;++i){char c="xy"[rng()%2];letters+=c;letters+=invert(c);}
            std::shuffle(letters.begin(),letters.end(),rng);
            std::vector<int> lengths(width,1);
            for(int i=width;i<n;++i)++lengths[rng()%width];
            size_t offset=0;
            for(int length:lengths){auto s=letters.substr(offset,length);offset+=length;w.push_back(cycle(s));}
            if(std::any_of(w.begin(),w.end(),[](auto& s){return s.empty();})){--trial;continue;}
            bool verdict=planar(w);Counters counts;
            if(verdict!=!Contract().solve(w).empty() || verdict!=Solver().solve(w) || verdict!=!Equation(counts,10000,true).solve(w).empty())
                throw std::logic_error("pairing discrepancy");
            verdict?++yes:++no;
        }
        Words skew(width,"x");
        skew[0]="yxY"+string(width,'X');
        if(monogon_planar(skew) || Solver().solve(skew) || !Contract().solve(skew).empty())
            throw std::logic_error("skew negative");
        ++no;
        if(comma)std::cout<<',';comma=true;
        std::cout<<"{\"width\":"<<width<<",\"positive\":"<<yes<<",\"negative\":"<<no<<"}";
    }
    std::cout<<"]\n";
}
