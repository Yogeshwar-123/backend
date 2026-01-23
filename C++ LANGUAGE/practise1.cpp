#include <iostream>
#include <cmath>
using namespace std;
int main(){
    int x ;
    cout << "Enter the number:";
    cin >> x;
    if (x>2 && x%2 == 0){
        cout << "The number is Even. ";
    }
    else if (x%2 != 0 && x%3 != 0){
        cout << "Prime number";
    }
    else{
        cout << "Odd number ";
    }
    

}