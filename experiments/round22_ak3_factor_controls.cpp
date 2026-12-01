// Verify a positive sphere by its based factors and the five shared donor conjugators.
#define AC_ROUND19_THREE_PRODUCTS_LIBRARY
#include "round19_ak3_three_products.cpp"
#include <sstream>
string free_join(string a,const string& b){
    for(char c:b){if(!a.empty() && a.back()==invert(c))a.pop_back();else a.push_back(c);}
    return a;
}
int main(){
    for(string mode;std::cin>>mode;){
        std::array<string,2> source;std::cin>>source[0]>>source[1];
        std::array<std::vector<string>,2> based{{{source[0]},{source[1]}}};
        auto row=source;
        for(int j=0;j<5;++j){
            int i,s;string g;std::cin>>i>>s>>g;if(g==".")g="";
            if(i!=(mode[std::min(j,3)]=='B') || (s!=1 && s!=-1))throw std::logic_error("invalid history");
            auto donor=based[1-i];if(s<0){reverse(donor.begin(),donor.end());for(auto& w:donor)w=inverse(w);}
            for(auto& w:donor)based[i].push_back(free_join(free_join(g,w),inverse(g)));
            string d=s>0?row[1-i]:inverse(row[1-i]);row[i]=free_join(row[i],free_join(free_join(g,d),inverse(g)));
            string check;for(auto& t:based[i])check=free_join(check,t);if(check!=row[i])throw std::logic_error("based product");
        }
        if(row!=std::array<string,2>{"x","y"})throw std::logic_error("endpoint");
        int i=mode.back()=='B';auto actual=based[i];actual.push_back(inverse(row[i]));
        int n;std::cin>>n;if(n!=int(actual.size()))throw std::logic_error("boundary width");
        string total;for(auto& t:actual){string coeff;std::cin>>coeff;if(canonical(product(t,{}))!=canonical(product(coeff,{})))throw std::logic_error("cuff mismatch");total=free_join(total,t);}
        if(!total.empty())throw std::logic_error("nontrivial product");std::cout<<n<<std::endl;
    }
}
