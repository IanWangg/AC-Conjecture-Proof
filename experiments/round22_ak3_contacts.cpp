// Independent enumeration of the children named in a negative proof.
#define AC_ROUND19_THREE_PRODUCTS_LIBRARY
#include "round19_ak3_three_products.cpp"
#include <sstream>
int main(){
    string line;while(std::getline(std::cin,line)){
        std::istringstream input(line);int i,p;input>>i>>p;Words w;string s;while(input>>s)w.push_back(s);
        std::set<Words> kids;
        if(i==-1){
            for(size_t a=0;a<w.size();++a)for(size_t b=a+1;b<w.size();++b)
                if(w[a]==canonical(inverse(w[b]))){
                    auto v=w;v.erase(v.begin()+b);v.erase(v.begin()+a);kids.insert(v);
                }
        }else{
            auto r=w.at(i);if(p>=0){
                std::set<std::pair<int,int>> sums{{0,0}};
                for(size_t j=0;j<w.size();++j)if(j!=size_t(i)){
                    auto [x,y]=vector(w[j]);auto nxt=sums;for(auto [a,b]:sums)nxt.emplace(a+x,b+y);sums.swap(nxt);
                }
                string seg;
                for(size_t d=1;d<r.size();++d){
                    char c=r[(p+d)%r.size()];auto [a,b]=vector(seg);
                    if(c==invert(r[p]) && sums.count({-a,-b}))return 1;
                    seg+=c;
                }
            }
            for(size_t a=0;a<r.size();++a)if(p<0 || a==size_t(p)){
                auto left=rotate(r,(a+1)%r.size());
                for(size_t j=0;j<w.size();++j)if(j!=size_t(i))for(size_t b=0;b<w[j].size();++b)
                    if(w[j][b]==invert(r[a])){
                        auto image=canonical(product(left,rotate(w[j],b)));Words v;
                        for(size_t l=0;l<w.size();++l)if(l!=size_t(i) && l!=j)v.push_back(w[l]);
                        if(!image.empty())v.push_back(image);
                        std::sort(v.begin(),v.end());kids.insert(v);
                    }
            }
        }
        std::cout<<"[";bool comma=false;for(auto& v:kids){if(comma)std::cout<<',';comma=true;std::cout<<json_array(v);}
        std::cout<<"]"<<std::endl;
    }
}
