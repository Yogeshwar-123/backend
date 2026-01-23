# def format_name(f_name,l_name):
#     """hello world how are you im not good at all here ,
#     please follow my work and begin the bad in me 
#     and help me to become very bad,
#     and dont do any good to me """
    
#     formated_f_name=f_name.title()
#     formated_l_name=l_name.title()
#     return f"{formated_f_name} {formated_l_name}"


# formatted_name=format_name(f_name="angesh",l_name="luvis")
# print(formatted_name)

### project Calculator 
print("_____________________________")
print("|        calculator         |")
print("|___________________________|")
print("|   ___   ___   ___   ___   |")
print("|  | 1 | | 2 | | 3 | | + |  |")
print("|  |___| |___| |___| |___|  |")
print("|  | 4 | | 5 | | 6 | | - |  |")
print("|  |___| |___| |___| |___|  |")
print("|  | 7 | | 8 | | 9 | | * |  |")
print("|  |___| |___| |___| |___|  |")
print("|  | . | | 0 | | = | | / |  |")
print("|  |___| |___| |___| |___|  |")
print("|___________________________|")
def add(n1,n2):
    return n1+n2
def subtract(n1,n2): 
    return n1-n2 
def multiply(n1,n2):
    return n1*n2 
def division(n1,n2):
    return n1 // n2
# to trigar the functions and make use of it 
operations={
    "+":add,
    "-":subtract,
    "*":multiply,
    "//":division
    
}
def calculator():
    should_accumulate=True
    num1=float(input("enter your first number:"))

    while should_accumulate: 
        
        for symbol in operations:
            print(symbol)
        operation_symbol=input("pick an operation symbol:")
        num2=float(input("enter your next number:"))
        answer=operations[operation_symbol](num1,num2)
        print(f"{num1} {operation_symbol} {num2} = {answer}")
        
        choice=input(f"type 'y' to continue calculating with {answer} or type 'n' to start a new calculation.")


        if choice == "y":
            num1=answer
        else:
            should_accumulate=False
            print("\n"*20)
            calculator()
    
    

calculator()