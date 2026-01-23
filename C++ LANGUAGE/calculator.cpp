// #include <iostream>
// using namespace std;
// int main(){
//     char op;
//     double num1;
//     double num2;
//     double result;

//     cout << "********** Calculator ***********\n";
//     cout << "Enter either (+ - * /):";
//     cin >> op;
//     cout << "Enter Value 1:";
//     cin >> num1;
//     cout << "Enter Value 2:";
//     cin >> num2;
//     switch(op){
//         case '+':
//         cout << num1 + num2 <<'\n';
//         break;
//         case '-':
//         cout << num1 - num2 <<'\n';
//         break;
//         case '*':
//         cout << num1 * num2 <<'\n';
//         break;
//         case '/':
//         cout << num1 / num2 <<'\n';
//         break;
        

//     }

//     cout << "**************--END--**************";


// }

// Ternary operator:Replacement to an if/else statement
// #include <iostream>
//  using namespace std;
//  int main(){
//     // int number = 8;
//     // number % 2 ? cout << "ODD" : cout << "Even";

//     bool hungry = false;
//     // hungry ? cout << "You are hungry!" : cout << "You're not hungry!";
//     cout << (hungry ? "You're hungry!" : "You'are not hungry!"); 
//     return 0;
//  }

//Conditional operators 
// #include <iostream>
// using namespace std;
// int main(){
//     int temp;
//     cout << "Enter the temperture:";
//     cin >> temp;
//     if (temp > 0 && temp < 30){
//         cout << "the temperature is low.";
//     }
//     else if (temp > 30 && temp < 69 ){
//         cout << "the temperature is moderate.";  
//     }
//     else {
//         cout  << " the temperature is high.";
//     }

    
    
// }  

// temperature convertor 
#include <iostream>
using namespace std;
int main(){
    double temp;
    char unit;
    cout << "**************Temperature conversion****************\n";
    cout<<"F=Fahrenheit\n";
    cout<<"C=Celsius\n";
    cout << "What unit would you like to convert to:";
    cin >> unit;
     
    if (unit == 'F' || unit == 'f'){
        cout << "Enter the temperature in celsius:";
        cin >> temp;
        temp = (1.8 * temp)+32.0;
        cout<<"the fahrenheit temperature is: "<<temp<<'\n';
    }
    else if (unit == 'C' || unit == 'c'){
        cout << "Enter the temperature in fehrenheit:";
        cin >> temp;
        temp = (temp - 32)/1.8;
        cout << "The Celsius temperature is: "<<temp;
    }
    else{
        cout << "Enter only in fahrenheit or celcius!" ;
    }
cout<< "****************************************";
    }


