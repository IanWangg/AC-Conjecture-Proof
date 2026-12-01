// Search the reduced diagrams left by a certified set of forbidden turn contacts.
// The caller separately decides every aligned inverse-pair deletion.
#define ROUND22_REDUCED_LIBRARY
#include "round22_ak3_reduced.cpp"
int main(){
    Word line;while(std::getline(std::cin,line)){
        std::istringstream in(line);int n;in>>n;List w(n);
        for(auto& s:w){in>>s;s=Reduced::canon(cycle(s));}
        std::sort(w.begin(),w.end(),[](auto& a,auto& b){return a.size()==b.size()?a<b:a.size()<b.size();});
        Reduced r;auto h=r.mark(w);std::vector<short> turns;
        for(int i=0;i<n;++i)if(i==0 || w[i]!=w[i-1])turns.insert(turns.end(),h[i].begin(),h[i].end());
        int m=r.alphabet.size();
        r.allowed.assign(2*m,std::vector<unsigned char>(2*m));
        for(auto a:turns)for(auto b:turns)r.allowed[m+a][m+b]=a!=-b && r.ch(a)==inv(r.ch(b));
        int count;in>>count;
        for(int k=0;k<count;++k){size_t i,j;in>>i>>j;auto a=turns.at(i),b=turns.at(j);r.allowed[m+a][m+b]=r.allowed[m+b][m+a]=0;}
        bool yes=r.solve(h);std::cout<<yes<<' '<<r.joins<<' '<<r.splits<<std::endl;
    }
}
