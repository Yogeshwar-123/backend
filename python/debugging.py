# def my_function():
#     for i in range(1,21 ):
#         if i == 20:
#             print("you got the number")
# my_function() 


# from random import randint
# dice_image=["👍","😁","😂","😘"]
# dice_num=randint(0,3)
# print(dice_image[dice_num])


# year=int(input("select the year that you born:"))

# if year > 1987 or year < 1994:
#     print("Your Are Lucky Cham")
# elif year >= 1998:
#     print("Hello Bacha ")


    
# try:
#     age=int(input("enter your birth year:"))
# except ValueError:
#     print("you have typed an invalid input ,please correct it and run ur code again.")
#     age=int(input("enter your birth year:"))
    
# if age > 18:
#     print("Your eligible for driving and You can drive any car you want.")
# else:
#     print("Your not eligible for driving and You cant drive any car.")
    
    
import random 
import math
def mutata(a_list):
    b_list=[]
    new_item=0
    for item in a_list:
        new_item = item*2
        new_item += random.randint(1,3)
        new_item += math.add(new_item,item)
    b_list.append(new_item)
    print(b_list)
mutata([1,2,4,6,7,9])