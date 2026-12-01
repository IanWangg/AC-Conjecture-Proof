// Reconstruct every forbidden contact and its uncoloured spherical subgoal.
#define AC_ROUND19_THREE_PRODUCTS_LIBRARY
#include "round19_ak3_three_products.cpp"
#include <sstream>
int main(){
    string line;while(std::getline(std::cin,line)){
        std::istringstream in(line);int b;in>>b;Words ws(b);for(auto& w:ws)in>>w;
        auto types=ws;std::sort(types.begin(),types.end(),[](auto& x,auto& y){return x.size()!=y.size()?x.size()<y.size():x<y;});
        types.erase(std::unique(types.begin(),types.end()),types.end());
        std::vector<std::pair<string,int>> turns;for(auto& w:types)for(size_t p=0;p<w.size();++p)turns.emplace_back(w,p);
        size_t k;in>>k;std::cout<<"[";
        for(size_t t=0;t<k;++t){
            size_t i,j;in>>i>>j;auto [u,p]=turns.at(i);auto [v,q]=turns.at(j);
            if(u==v || u[p]!=invert(v[q]))return 1;
            auto out=ws;out.erase(std::find(out.begin(),out.end(),u));out.erase(std::find(out.begin(),out.end(),v));
            auto merged=canonical(product(rotate(u,(p+1)%u.size()),rotate(v,q)));
            if(!merged.empty())out.push_back(merged);
            std::sort(out.begin(),out.end());if(t)std::cout<<',';std::cout<<json_array(out);
        }std::cout<<"]"<<std::endl;
    }
}
