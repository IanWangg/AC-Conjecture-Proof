#define ROUND23_NEIGHBOR_LIBRARY
#define ROUND23_CONTACT_LIBRARY
#include "round23_ak3_search_neighbor.cpp"
#include "round23_ak3_search_contact.cpp"
int main(){
    Triple row;
    while(cin>>row[0]>>row[1]>>row[2]){
        bool result=pants(row);assert(result==contact(row));cout<<result<<'\n';
    }
}
