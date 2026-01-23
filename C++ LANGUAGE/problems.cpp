///// Write a program that takes an integer as input and prints whether the number is Even or Odd.?
// #include<iostream>
// using namespace std;
// int main(){
//     int number;
//      cout << "Enter the value to check wheather it is even or odd:";
//      cin >> number;
//      if (number % 2 == 0){
//         cout << number << " is even number.";
//      }
//      else{
//         cout<<number << " is odd number.";
//      }

//     return 0;
// }

///// Take a number as input and determine whether it is positive, negative, or zero.

// #include <iostream>
// using namespace std;

// int main(){

//     int number ;
//     cout << "Enter the number:";
//     cin >> number;
//     if (number > 0){
//         cout <<number <<" is a Positive number.";
//     }
//     else if(number == 0){
//         cout <<number <<" is Zero.";

//     }
//     else{
//             cout <<number <<" is a Negetive number.";
//     }
// }

/////Input two integers and print the larger number. If both are equal, print a suitable message.
// #include<iostream>
// using namespace std;
// int main (){
//     int number1,number2;
//     cout << "Enter first number: ";
//     cin >> number1;
//     cout <<"Enter second number:";
//     cin >> number2;

//     if (number1 > number2){
//         cout << "large number is:"<<number1;

//     }
//     else if(number2 > number1){
//         cout << "large number is:"<<number2;
    
//     }
//     else{
//         cout << "Both numbers are equal";
//     }
// }
///// Input a person's age and check if they are eligible to vote (age ≥ 18).
// #include <iostream>
// using namespace std;
// int main(){
//     int number ;
//      cout<< "Enter your age:";
//      cin>>number;
//     if ( number >= 18){
//         cout<< "Your eligible to vote.";
    
//     }
//     else{
//     cout << "Your not eligible to vote.";
//     }
// }

///// Grade Calculator
///// Input marks (0–100) and assign grades:

///// ≥ 90 → A

///// ≥ 75 → B

///// ≥ 60 → C

///// ≥ 40 → D

///// < 40 → Fail
// #include<iostream>
// using namespace std;
// int main(){
//     int number;
//     cout << "Enter you score;";
//     cin >> number;
//     if (number >= 90){
//         cout<<"Your grade is: A";
//     }
//     else if (number >= 75){
//         cout << "Your grade is: B";
//     }
//     else if (number >= 60){
//         cout << "Your grade is: C";
//     }
//     else if (number >= 40){
//         cout << "Your grade is: D";
//     }
//     else{
//         cout << "You failed in this exam.";
//     }
// }

/////Input a year and check whether it is a leap year.
// #include <iostream>
// using namespace std;
// int main()
// {
//     int number;
//     cout << "Enter year:";
//     cin >> number;
//     if ( number%4 == 0){
//         cout << number <<" is leap year";
//     }
//     else{
//         cout<<number<< " is not leep year.";
//     }
// }
////// Take three integers as input and print the largest one using if–else.

// #include <iostream>
// using namespace std;

// int main() {
//     int a, b, c;

//     cin >> a >> b >> c;

//     if (a >= b && a >= c) {
//         cout << a << " is the largest";
//     }
//     else if (b >= a && b >= c) {
//         cout << b << " is the largest";
//     }
//     else {
//         cout << c << " is the largest";
//     }

//     return 0;
// }

////// Input a number and check whether it is divisible by both 5 and 11.
// #include <iostream>
// using namespace std;
// int main(){
//     int number;
//     cout << "Enter the number:";
//     cin >> number;
//     if (number % 5 == 0 && number % 11 == 0){
//         cout<<number<<" is divisible by both 5 and 11.";

//     }
//     else if (number % 5 == 0){
//         cout << number << " is divisible by 5.";
//     }
//     else if (number % 11 == 0){
//         cout << number << " is divisible by 11.";
//     }
//     else{
//         cout << number <<" is not divisible by both and 5 and 11.";
//     }

// } 
///// Input a character and check whether it is:

///// Uppercase letter

///// Lowercase letter

///// Digit

