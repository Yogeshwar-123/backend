// #include <iostream>
// using namespace std;
// namespace first{
//     int x = 1;
// }
// namespace second{
//     int x = 2;
// }
// int main(){
//     int x = 0 ;
//     cout << second:: x ;

// }


#include <iostream>
#include <vector> 

using namespace std ;

// typedef std :: vector < std:: pair<std::string, int >> pairlist_t;
// typedef std :: string text_t; 
// typedef int number_t ;
using text_t = string;
using number_t = int;

int main(){
    text_t firstName = "Bro" ;
    number_t age = 19;

    cout << firstName <<" is "<< age <<" years old."<< '\n';
}