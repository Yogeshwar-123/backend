#include <iostream>
#include <cmath>
using namespace std;
int main(){
    string name;
    cout << "Enter your name:";
    getline(cin,name);
    // if (name.length() > 12){
    //     cout << "Your name can't be over 12 characters";

    // }
    // else{
    //     cout<<"Welcome "<<name;
    // }
    // if (name.empty()){
    //     cout << "the name is empty ";
    // }
    // else{
    //     cout << "You have enter the name.";
    // }
    // name.clear();
    // cout << "Hello" << name;
    // return 0;
    /////////////used to append /add new value in the input or the word already exist.
    // name.append("@gmail.com");
    // cout << "Your username is now: " <<name <<;
    // cout << name.at(0);
    ///// to insert a value at particular position 
    // string val1 =name.insert(0,"L");
    // cout <<"Your name is changed to "<<val1;
    //////use to find wheathe the word is inside or not .
    // cout << name.find(' ');
    ///// used to erase particular word section from the word
    cout  << name.erase(0,3);

    return 0;
     

}