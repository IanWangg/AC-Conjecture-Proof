// Native integer verification of the reduced-diagram vertex bound.
#define AC_ROUND19_THREE_PRODUCTS_LIBRARY
#include "round19_ak3_three_products.cpp"
#include <sstream>
struct Corner {char letter;int next;string type;size_t index;bool reverse;};
int main(int argc,char** argv){
    string line;while(std::getline(std::cin,line)){
        std::istringstream in(line);
        int b;in>>b;std::map<string,int> count;size_t N=0;
        for(int i=0;i<b;++i){string w;in>>w;++count[canonical(w)];N+=w.size();}
        Words classes;for(auto& [w,n]:count)classes.push_back(w);
        std::sort(classes.begin(),classes.end(),[](auto& a,auto& b){return a.size()==b.size()?a<b:a.size()<b.size();});
        std::vector<Corner> turns;std::vector<int> mult;
        for(auto& w:classes){
            int offset=turns.size();string back=canonical(inverse(w)),base=std::min(w,back);
            size_t shift=w==base?0:(base+base).find(inverse(w));
            for(size_t j=0;j<w.size();++j){
                turns.push_back({w[j],offset+int((j+1)%w.size()),base,w==base?j:(shift+w.size()-1-j)%w.size(),w!=base});
                mult.push_back(count[w]);
            }
        }
        std::set<std::pair<size_t,size_t>> barred;
        if(argc>1){size_t m;in>>m;for(size_t z=0;z<m;++z){size_t i,j;in>>i>>j;barred.emplace(i,j);barred.emplace(j,i);}}
        long long scale;in>>scale;size_t t=turns.size();std::vector<long long> theta(t);
        for(auto& v:theta)in>>v;
        std::vector<long long> beta;long long a;while(in>>a)beta.push_back(a);
        const long long infinity=1LL<<55;
        std::vector<std::vector<long long>> cost(t,std::vector<long long>(t,infinity));
        std::map<std::pair<int,int>,long long> bias;
        size_t used=0;
        for(size_t i=0;i<t;++i)for(size_t j=0;j<t;++j){
            auto& p=turns[i];auto& q=turns[j];
            if(p.letter!=invert(q.letter) || barred.count({i,j}))continue;
            if(p.type==q.type && p.index==q.index && p.reverse!=q.reverse)continue;
            auto opposite=bias.find({j,p.next});
            long long value=opposite==bias.end()?beta.at(used++):-opposite->second;
            bias[{i,q.next}]=value;cost[i][q.next]=theta[i]+value;
        }
        if(used!=beta.size() || scale<=0)return 1;
        for(size_t k=0;k<t;++k)for(size_t i=0;i<t;++i)if(cost[i][k]!=infinity)
            for(size_t j=0;j<t;++j)if(cost[k][j]!=infinity){
                cost[i][j]=std::min(cost[i][j],cost[i][k]+cost[k][j]);
                if(i==j && cost[i][j]<scale)return 1;
            }
        long long total=std::inner_product(mult.begin(),mult.end(),theta.begin(),0LL);
        if(total>=scale*(static_cast<long long>(N/2)-b+2))return 1;
        std::cout<<total<<std::endl;
    }
}
