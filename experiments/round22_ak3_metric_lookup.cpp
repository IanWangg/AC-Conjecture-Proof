// Optional Cayley automata. Each recorded value is a lower bound on the
// number of surviving faces after killing the other relator in a finite quotient.
#include <fstream>
struct Metric22{
    struct Table{int budget;std::vector<std::array<int,4>> next;std::vector<unsigned char> value;};
    std::vector<Table> tabs;
    Metric22(const std::string& a,const std::string& b){
        const char* name=std::getenv("AK_METRICS");if(!name)return;
        std::ifstream manifest(name);if(!manifest)throw std::runtime_error("metric manifest");
        std::string path;int slot;while(manifest>>slot>>path){
            std::ifstream f(path,std::ios::binary);if(!f)throw std::runtime_error("metric file");
            auto read=[&](){int n=0;f.read(reinterpret_cast<char*>(&n),4);return n;};
            int n=read();Table t;t.budget=slot;t.next.resize(n);
            f.read(reinterpret_cast<char*>(t.next.data()),n*sizeof(t.next[0]));
            while(f.peek()!=EOF){auto word=[&](){int m=read();std::string s(m,' ');f.read(s.data(),m);return s;};
                auto u=word(),v=word();if(u!=a || v!=b){f.seekg(n,std::ios::cur);continue;}
                t.value.resize(n);f.read(reinterpret_cast<char*>(t.value.data()),n);tabs.push_back(std::move(t));break;}
        }
    }
    bool permits(std::string_view w,int a,int b)const{
        for(auto& t:tabs){int k=t.budget?b:a;if(k>=3)continue;
            int z=0;for(char c:w)z=t.next[z][c=='x'?0:c=='X'?1:c=='y'?2:3];
            if(t.value[z]>k)return false;
        }return true;
    }
};
