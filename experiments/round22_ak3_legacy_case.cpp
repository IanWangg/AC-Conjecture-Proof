// One equation from the unmodified Round 21 receiver menu and rooted contraction class.
#define main round21_complete_program
#include "round21_ak3_four_products.cpp"
#undef main
#include <sstream>
int main(int argc,char**argv){
    string mode,a,b;int index;size_t cap=argc>1?std::stoull(argv[1]):500000;
    while(std::cin>>mode>>index>>a>>b){
        uint64_t histories=0;auto q=cases({a,b},mode,histories).at(index);
        Counters counts;Equation eq(counts,cap,true);auto hit=eq.solve(q.boundary);
        std::cout<<counts.contractions<<' '<<counts.memo_hits<<' '<<counts.terminal<<' '<<(!hit.empty())<<std::endl;
    }
}
