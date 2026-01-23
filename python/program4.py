## code --1  
# class Student:
    
#     def __init__(self , name,marks):
#         self.name=name
#         self.marks=marks
#         print("adding student datials")
# s1=Student("Ronaldo","98")
# print(s1.name,s1.marks)
# s2=Student("Yashwanth","99")
# print(s2.name,s2.marks)
## code --2

# class student:
#     collage_name="Mallareddy Vishwavidyapeeth"
    
#     def __init__(self,name,branch):
#         self.name=name
#         self.branch=branch
        
#     def welcome(self):
#         print("welcome student,",self.name)
        
#     def get_marks(self):
#         return self.branch
# s1=student("yashwanth","cse-ai")
# s1.welcome()
# print(s1.get_marks())

## code --3
#practise problem
# class student:
#     def __init__(self,name,branch,marks):
#         self.name=name
#         self.branch=branch
#         self.marks=marks
        
        
         
#     def get_avg(self):
#         sum=0
#         for i in self.marks:
#             sum += i
#         print("hi",self.name,"your average score is:",sum//6)
            
            
# s1=student("Yashwanth","cse-ai",[98,92,94,100,100,100])
# s1.get_avg()

# s1.name="Robert"
# s1.get_avg()

## code --5
# class car:
#     def __init__(self,brand,type,cost):
#         self.brand=brand
#         self.type=type
#         self.cost=cost
#     def branding(self):
#         print("My car",self.brand,"costs",self.cost,"it is",self.type,"type car" )
# car1=car("bmw","sedan","1.7cr")
# car1.branding()

## code --6

class account:
    
    def __init__(self,balance,acc):
        self.balance=balance
        self.acc=acc
        
    def debit(self,amount):
        self.balance =int(self.balance) - amount
        print("Rs.",amount,"was debited to your account")
        print("total balance=",self.get_balance())
        
    def credit(self,amount):
        self.balance += amount
        print("Rs.",amount,"was credited to your account")
        print("total balance=",self.get_balance())
        
        
    def get_balance(self):
        return self.balance
        
        
        
        
acc1=account("100000","18826")
acc1.debit(100)
acc1.credit(400)