// A receiver change fixes the intermediate pair of cyclic classes: (U,B).
// Compare every candidate to two independent cyclic three-cuff tests.
#define ROUND23_NEIGHBOR_LIBRARY
#define ROUND23_CONTACT_LIBRARY
#include "round23_ak3_search_neighbor.cpp"
#include "round23_ak3_search_contact.cpp"
struct Row{string word,doubled;vector<string> partners;};
static set<string> touching(string a,string b,bool audit){
    set<string> rims;
    auto left=variants(a),right=variants(b);
    for(const auto& u:left)for(const auto& v:right){
        if(audit){
            auto w=round01::cyclic_product(u,v,a.size()+b.size());
            if(w)rims.insert(*w);
        }else rims.insert(round01::canonical_reduced(cyclic(u+v)));
    }
    return rims;
}
struct Probe{
    vector<string> fragments;
    explicit Probe(const string& word){
        size_t k=min<size_t>(14,word.size()/2);
        // A cyclic cut can split at most one of two disjoint fragments.
        for(size_t j:{size_t(0),k}){
            string f=word.substr(j,k);
            fragments.push_back(f);fragments.push_back(inverse(f));
        }
    }
    bool possible(const string& doubled)const{
        for(auto& f:fragments)if(doubled.find(f)!=string::npos)return true;
        return false;
    }
};
#ifndef ROUND23_TWO_LIBRARY
int main(int argc,char**argv){
    if(argc!=6)return 2;
    // Independently prepared expanded markings and predicted source charts.
    ifstream f(argv[1]),r(argv[2]),markings(argv[3]),charts(argv[4]);
    ofstream out(argv[5]);Words p;Index expanded;
    while(r>>p[0]>>p[1])insert_orbit(expanded,frame(p),code(p));
    size_t marked=0;
    while(markings>>p[0]>>p[1]){assert(expanded.count(p[0]+"\t"+p[1]));++marked;}
    assert(marked==expanded.size());
    unordered_map<string,vector<string>> by_first;
    for(auto& [key,src]:expanded){
        size_t k=key.find('\t');string a=key.substr(0,k),b=key.substr(k+1);
        if(abs(exponent(a,'x'))!=1)swap(a,b);
        assert(abs(exponent(a,'x'))==1&&exponent(a,'y')==0&&abs(exponent(b,'y'))==1);
        by_first[a].push_back(b);
    }
    vector<Row> rows;
    for(auto& [a,bs]:by_first)rows.push_back({a,a+a,move(bs)});
    size_t prefixes=0,checked=0,matches=0,num=0,chart_count=0;
    while(f>>p[0]>>p[1]){
        ++num;
        for(int slot:{0,1}){
            auto v=frame({p[slot],p[1-slot]});
            for(int s:{1,-1})for(int t:{1,-1}){
                auto rotated=image(image(v,"x"+power('y',-s),"y"),"x","y"+power('x',-t));
                string a=round01::canonical_reduced(rotated[0]),b=round01::canonical_reduced(rotated[1]);
                Words reference;charts>>reference[0]>>reference[1];assert(reference[0]==a&&reference[1]==b);
                ++chart_count;
                auto rims=touching(a,b,false);
                assert(rims==touching(a,b,true));
                Probe from_a(a),from_b(b);
                for(auto& row:rows){
                    bool ok=rims.count(row.word);
                    if(row.word.size()>a.size()+b.size()){
                        bool left=from_a.possible(row.doubled)&&pants({a,b,row.word});
                        bool right=from_b.possible(row.doubled)&&contact({a,b,row.word});
                        assert(left==right);ok=left;
                    }
                    if(!ok)continue;
                    ++prefixes;
                    for(auto& end:row.partners){
                        ++checked;
                        bool hit=pants({b,row.word,end});
                        assert(hit==contact({b,row.word,end}));
                        if(hit){
                            if(matches++<10)cerr<<"two-product candidate "<<code(p)<<" => "<<expanded.at(code({row.word,end}))<<"\n";
                        }
                    }
                }
            }
        }
    }
    string extra;assert(!(charts>>extra));
    assert(f.eof()&&r.eof()&&markings.eof()&&num);
    out<<"{\"forward\":"<<num<<",\"charts\":"<<chart_count<<",\"reverse_markings\":"<<expanded.size()
       <<",\"first_rows\":"<<rows.size()<<",\"compatible_first_rows\":"<<prefixes
       <<",\"second_tests\":"<<checked<<",\"hits\":"<<matches<<"}\n";
}
#endif
