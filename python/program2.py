## FUNCTIONS & RECURTION
# first -- funstion
# def cost(a,b):
#     sum = a+b
#     print(sum)
#     return sum 
# cost(2,29)
# cost(12,333)

# # second --code
# def cost(a,b):
#     # sum = a+b
#     # print(sum)
#     return sum 
# sum=cost(2,29)
# sum=cost(12,333)
# print(sum)
# print(sum)

#third --code
# def print_hello():
#     print("hello")
# output=print_hello()
# print(output)
#fouth --code
# def calculate_sum(a,b,c):
#     sum=a+b+c
#     avg=sum//3
#     print(avg)
#     return avg 
# calculate_sum(3,5,8)
# 5 th --code

# cities=["hyderabad","bengulure","chennai","mumbai","kolkata","delhi"]
# heroes=["superman","thor","ironman","captain america","antman"]
# def print_len(list):
#     print(len(list))
    
# def print_list(list):
#     for item in list:
#         print(item,end=" ")
# print_list(cities)

## 6th --code
## factorial of given number
# def cal_fact(n):
#     fact=1
#     for i in range(1,n+1):
#         fact *= i 
#     print(fact)
# cal_fact(3)

##7th --code
## usd to ind 
# def convert_sub(usd_val):
#     ind_val=usd_val*83
#     print(usd_val,"usd=",ind_val,"inr=")
# convert_sub(8)

##8th --code

# def convert():
#     for i in range(1,11):
#         if (i%2 == 0):
#             print("even")
#         else:
#             print("odd")
# convert()


##RECURSION
# def show(n):
#     if (n == 0):
#         return
#     print(n)
#     show(n-1)
#     print("end")
# show(6)

## factorial
# def fact(n):
#     if ( n == 1 or n == 0):
#         return 1 
#     return fact(n-1)*n 
# print(fact(4))

# def convt_sum(n):
#     if n == 0:
#         return 0
#     return convt_sum(n-1)+n
# sum=convt_sum(10)
# print(sum)
def print_list(list,idx=0):
    if (idx == len(list)):
        return
    print(list[idx])
    print_list(list,idx+1)
fruits=["apple","banana","grapes","orange","water melon","mango","gauva"]
print_list(fruits)    
    