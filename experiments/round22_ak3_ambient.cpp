// Infer the unique outer automorphism from two determinant-one markings.
// Row operations reduce the ambient (output) matrix, then undo the substitutions.
#define AC_ROUND19_THREE_PRODUCTS_LIBRARY
#include "round19_ak3_three_products.cpp"
using M22=std::array<int,4>;
using Basis22=std::array<string,2>;
M22 multiply22(M22 a,M22 b){return {a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],
                                       a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]};}
M22 invert22(M22 a){int d=a[0]*a[3]-a[1]*a[2];if(abs(d)!=1)throw std::logic_error("singular chart");
    return {d*a[3],-d*a[1],-d*a[2],d*a[0]};}
string sub22(const string& w,const Basis22& b){
    string s;for(char c:w){int j=tolower(c)=='y';for(char t:islower(c)?b[j]:inverse(b[j])){if(!s.empty() && s.back()==invert(t))s.pop_back();else s+=t;}}return s;
}
Basis22 lift22(M22 a){
    for(int i:{0,1})for(int e:{1,-1}){M22 z=a;
        for(int j:{0,1})z[2*i+j]+=e*a[2*(1-i)+j];
        if(abs(z[2*i])+abs(z[2*i+1])>=abs(a[2*i])+abs(a[2*i+1]))continue;
        auto lower=lift22(z);Basis22 shear{"x","y"};
        shear[1-i]+=e==1?inverse(shear[i]):shear[i];
        for(auto& s:lower)s=sub22(s,shear);return lower;
    }
    Basis22 out;for(int j:{0,1}){if(abs(a[j])+abs(a[2+j])!=1)throw std::logic_error("terminal");
        out[j]=a[j]==1?"x":a[j]==-1?"X":a[2+j]==1?"y":"Y";}return out;
}
int main(){
    std::vector<Basis22> rows;Basis22 row;while(std::cin>>row[0]>>row[1])rows.push_back(row);
    std::set<std::array<int,5>> result;std::map<std::pair<M22,string>,string> cache;
    auto mapped=[&](M22 m,string s){auto [it,add]=cache.try_emplace({m,s});if(add)it->second=canonical(product(sub22(s,lift22(m)),{}));return it->second;};
    auto matrix=[](const Basis22& z){auto [a,c]=vector(z[0]);auto [b,d]=vector(z[1]);return M22{a,b,c,d};};
    for(int i=0;i<int(rows.size());++i)for(int j=0;j<int(rows.size());++j)if(i!=j)
    for(int f:{0,1})for(int g:{0,1})for(int t:{1,-1})for(int e:{1,-1}){
        string donor=canonical(t==1?rows[j][g]:inverse(rows[j][g])),goal=canonical(e==1?rows[j][1-g]:inverse(rows[j][1-g]));
        M22 target=matrix({donor,goal});
        for(int s:{0,1,-1}){
            auto src=matrix({rows[i][f],rows[i][1-f]});src[1]+=s*src[0];src[3]+=s*src[2];
            auto m=multiply22(target,invert22(src));if(mapped(m,rows[i][f])!=donor)continue;
            auto u=mapped(m,rows[i][1-f]);bool ok=u==goal;
            if(s){auto v=s==1?donor:inverse(donor);
                ok=(goal.size()>u.size()+v.size())?bool(positive_bridge(u,v,goal)):bool(zero_bridge(u,v).count(goal));}
            if(ok)result.insert({int(s!=0),i+1,f,j+1,g});
        }
    }
    for(auto z:result)std::cout<<z[0]<<' '<<z[1]<<' '<<z[2]<<' '<<z[3]<<' '<<z[4]<<'\n';
return 0;
}
