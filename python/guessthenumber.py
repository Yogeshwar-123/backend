# logo="""
# ///   ____                       _   _          
# ///  / ___|_   _  ___  ___ ___  | |_| |__   ___ 
# /// | |  _| | | |/ _ \/ __/ __| | __| '_ \ / _ |
# /// | |_| | |_| |  __/\__ \__ \ | |_| | | |  __/
# ///  \____|\__,_|\___||___/___/  \__|_| |_|\___|
# ///  _ __  _   _ _ __ ___ | |__   ___ _ __      
# /// | '_ \| | | | '_ ` _ \| '_ \ / _ \ '__|     
# /// | | | | |_| | | | | | | |_) |  __/ |        
# /// |_| |_|\__,_|_| |_| |_|_.__/ \___|_|        """
# print(logo)

# from random import randint

# EASY_LEVEL_TURNS=10
# HARD_LEVEL_TURNS=5 
# turns=0

# def check_answer(user_guess,actual_number,turns):
#     if user_guess > actual_number:
#         print("Too high")
#         return turns - 1
#     elif user_guess < actual_number:
#         print("Too low")
#         return turns - 1
#     else:
#         print(f"you got it! the answer was {actual_number}")
        
        
# def set_difficulty():
#     level = input("Choose a difficulty.Type 'easy' or 'hard':")
#     if level == "easy":
#         return EASY_LEVEL_TURNS
#     else:
#         return HARD_LEVEL_TURNS
        
    
        
        

# print("Welcome to the number Guessing Game!")

# def game():
#     print("I'm thinking of a number between 1 and 100.")

#     answer=randint(1,100)
#     # print(f"the correct answer:{answer}")


#     turns=set_difficulty()
    

#     guess=0 
#     while guess != answer:
        
#         print(f"You have {turns} attempts remaining to guess the number.")
#         guess = int(input("Guess the number:"))
#         turns = check_answer(guess,answer,turns)
#         if turns == 0:
#             print("you've run out of guesses,you lose.")
#             return 
#         elif guess != answer:
#             print("Guess again.")
            
            
        
# game()


logo="""

///   ____                       _   _          
///  / ___|_   _  ___  ___ ___  | |_| |__   ___ 
/// | |  _| | | |/ _ \/ __/ __| | __| '_ \ / _ |
/// | |_| | |_| |  __/\__ \__ \ | |_| | | |  __/
///  \____|\__,_|\___||___/___/  \__|_| |_|\___|
///  _ __  _   _ _ __ ___ | |__   ___ _ __      
/// | '_ \| | | | '_ ` _ \| '_ \ / _ \ '__|     
/// | | | | |_| | | | | | | |_) |  __/ |        
/// |_| |_|\__,_|_| |_| |_|_.__/ \___|_|       

"""

print(logo)

from random import randint
EASY_ANSWER=10
HARD_ANSWER=5
turns = 0 


def count_answer(user_answer,actual_answer,turns):
    if user_answer > actual_answer:
        print("Too High")
        return turns - 1
    elif user_answer < actual_answer:
        print("Too low")
        return turns - 1
    else:
        print(f"you got the answer : {actual_answer}")

def set_difficulty():
    level=input("the level is 'easy' or 'hard'")
    if level == "easy":
        return EASY_ANSWER
    else:
        return HARD_ANSWER
    
print("welcome to the game!")
def game():
    print("guess the number between 1 and 100:")
    answer=randint(1,100)
    
    turns=set_difficulty()
    
    guess=0
    while guess != answer:
        print(f"you have {turns} left of continue the game")
        guess=int(input("the guess number is:"))
        turns=count_answer(guess,answer,turns)
        if turns == 0:
            print("you've run out of guesses.")
        elif guess != answer:
            print("Guess the answer!")

game()