// while loop...........

// #include <iostream>
// using namespace std;
// int main(){

//     int val1;
//     do{
//     cout  << "Enter a Positive Number: ";
//         cin >> val1;
//  } while (val1 < 0);
        

    

//     cout  << "the val1:"<<val1;
//     return 0;

// }    

// for loop ..............
// #include<iostream>
// using namespace std;
// int main(){
//     cout<<"Lets Start the countdown!\n";
//     for(int i = 3;i>=1; i--){
//         cout<<" " <<i <<"....\n";
//     }
//     cout<< "Happy Republic day!\n";

// }

//////For loop problem 


// #include<iostream>
// using namespace std;
// int main(){

//     int number;
//     cout <<"Enter the number :";
//     cin >> number;

//     for (int i=0;i <=number;i++){
//         cout<<i<<". "<<"The number your going to enter is so special.\n";
//     }
//     cout<<"Your not giving me good number:";
// }
/// Break and Continue statements

// #include<iostream>
// using namespace std;
// int main(){
//         // int number;
//         int number1,number2;
//         // cout << "Enter the value:";
//         cin>>number1;
//         cin>> number2;
//     for (int i = 1;i<=number1; i++ ){
//         if (i == number2){  
//         break;
//         }
//     cout<<"the number is #: "<<"\n";
//     }
// }
    
// // }
//         for (int i = 1;i <= 10; i++){
//             if (i == 8){
//                 break;
//                 // cout<<"The number is found: ";
//             }
//         }


// }

// break statement : it helps to break after certain number 
// continue statement : it is use to skip particular number we wanted to.
// #include<iostream>
// using namespace std;
// int main(){
//     for (int i = 1; i <= 10; i++){
//         if(i == 6){
//             break;
           
//         }
//         // cout << i <<"\n";
//          cout <<"the number is found \n";
//     }
// }
////// Nested Loop.............

#include <iostream>
using namespace std;
int main()
{   
    int rows;
    int columns;
    char symbol;

    cout <<"How many rows?";
    cin>> rows;
    cout << "How many columns?";
    cin >> columns;
    cout<<"Enter a Symbol to use:";
    cin >> symbol;
    

   
     for (int i = 1;i<= rows;i++){
        for (int j=1;j<=columns;j++){
            cout<<symbol<<' ';

        }
        cout << ' ' << '\n';
     }
    
}