## code -- 1 

# to read this file

# f=open("text.txt","r")
# data=f.read()
# print(data)
# print(type(data))
# f.close()

## code -- 2 

## to write this file

# f=open("text.txt","w")
# f.write("what the fuck is this going on ?")
# f.close()

## code -- 3

## to append text

# f=open("text.txt","a")
# f.write("\nAre you really interested in this stuff?")
# f.close()

## code -- 4
# f=open("text.txt","r+")
# print(f.read())
# f.write("what is your name?")
# f.close()

## code -- 5
# f=open("text.txt","w+")
# print(f.read())
# f.write("hello")
# f.close()

## code -- 6
# with open("text.txt","r") as f:
#     data=f.read()
#     print(data)
    
# with open("text.txt","w") as f:
#     f.write("new data") 

## code -- 7
# import os
# os.remove("text.txt")

## code -- 8
# with open("textt.txt","r") as f:
#     data=f.read()
# new_data=data.replace("hi","hello")
# print(new_data)
# with open("textt.txt","w") as f:
#     f.write(new_data) 

## code -- 9
# def  check_for_word():
#     word="Yogeshwar"
#     with open ("textt.txt","r") as f:
#         data = f.read()
#         if (word in data) != -1):
#             print("Found",word)
#         else:
#             print("Not Found",word)
 
 
## code -- 8
# def  check_for_line():
#     word="Yogeshwar"
#     data=True
#     line_no=1
#     with open("textt.txt","r") as f:
#         while data:
#             data=f.readline()
#             if(word in data):
#                 print(line_no)
#                 return
#             line_no += 1
#     return -1

# check_for_line()
## code -- 9
count=0
with open("textt.txt","r") as f:
    data=f.read()
    print(data)
    
    # num =""
    # for i in range(len(data)):
    #     if(data[i] == ","):
    #         print(int(num))
    #         num =""
    #     else:
    #         num += data[i]
    nums=data.split(",")
    
    for i in nums:
        if (int(i)%2 == 0):
            count += 1
print(count)