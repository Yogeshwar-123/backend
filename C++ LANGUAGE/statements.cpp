#include <iostream>
using namespace std;
int main (){
    //if statements =do something if a condition is true.
    //               if not , then dont do it.
    int age;
    cout << "Enter your age:";
    cin >> age;

    // if (age >= 18){
    //     cout<<"Your eligible for Driving a car"; 
    // }
    // else if (age <= 0){
    //         cout<< "Your haven't been born.";
    // }
    // else{
    //     cout<< "Your are not eligible for driving.";
    // }
    // same as above statement,  we can add specify number without adding any statement to get result !
    

    switch(age){
        case 1:
        cout << "You cant drive!";
        break;
        case 2:
        cout << "Your not eligible for anything!";
    }
}