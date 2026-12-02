// Independent multi-file key count. Validate the TSV shape and sortedness.
#include <cassert>
#include <fstream>
#include <iostream>
#include <map>
#include <queue>
#include <string>
#include <vector>
using namespace std;
int main(int argc,char**argv){
    struct Head{string line;int source;};
    auto later=[](const Head& a,const Head& b){return a.line>b.line;};
    priority_queue<Head,vector<Head>,decltype(later)> queue(later);
    vector<ifstream> files;files.reserve(argc-1);
    for(int i=1;i<argc;++i){
        files.emplace_back(argv[i]);string s;
        if(!getline(files.back(),s))return 2;
        queue.push({s,i-1});
    }
    string previous;map<int,size_t> counts;
    while(!queue.empty()){
        auto top=queue.top();queue.pop();
        if(top.line!=previous){
            const auto &s=top.line;size_t k=s.find('\t');
            assert(k!=string::npos&&k>0&&k+1<s.size()&&s.find('\t',k+1)==string::npos);
            assert(s.compare(0,k,s,k+1,string::npos)<=0);
            ++counts[s.size()-1];previous=s;
        }
        string next;auto& file=files[top.source];
        if(getline(file,next)){
            assert(top.line<=next);
            queue.push({move(next),top.source});
        }else if(!file.eof())return 2;
    }
    cout<<"{";bool comma=false;
    for(auto [l,n]:counts){cout<<(comma?",":"")<<'"'<<l<<"\":"<<n;comma=true;}
    cout<<"}\n";
}
