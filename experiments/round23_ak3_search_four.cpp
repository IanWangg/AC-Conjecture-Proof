#define AC_ROUND18_TWO_PRODUCTS_LIBRARY
#include "round18_ak3_two_products.cpp"
int main(){
    std::array<std::string,4> row;
    while(std::cin>>row[0]>>row[1]>>row[2]>>row[3])
        std::cout<<sphere(row,row[1]==row[2]).has_value()<<'\n';
}
