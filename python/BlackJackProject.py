import random

def deal_card():
    cards=[1,2,3,4,5,6,7,8,9,10,10,10,10]
    card = random.choice(cards)
    return card

def calculate_score(cards):
    if sum(cards) == 21 and len(cards) == 2 :    
        return 0
    
    if 11 in cards and sum(cards) > 21 :
        cards.remove(11)
        cards.append(1)
        
    return sum(cards)
def compare(user_score,computer_score):
    if user_score == computer_score:
        return "Draw 😂"
    elif computer_score == 0:
        return "Lose,oppenent has a Blackjack 👍"
    elif user_score == 0:
        return "Win with a Blackjack😁"
    elif user_score > 21:
        return "you want over.You lose😘"
    elif computer_score > 21:
        return "Opponent went over.You win"
    elif user_score > computer_score:
        return "You win"
    else:
        return "You Lose"

def play_game():   
    user_cards=[]
    computer_cards=[]
    computer_score=-1
    game_end=False

    for i in range(2):
        user_cards.append(deal_card())
        computer_cards.append(deal_card())
        
    user_score = calculate_score(user_cards)
    computer_score=calculate_score(computer_cards)
    print(f"Your cards:{user_cards},current score:{user_score}")
    print(f"Computer first cards:{computer_cards[0]}")

    if user_score == 0 or computer_score == 0 or user_score > 21:
        game_end = True 
    else:
        user_input_deal = input("type 'y' to get another card,type 'n' to pass:")
        if user_input_deal == "y":
            user_cards.append(deal_card())
        else:
            game_end = True 
            
    while computer_score != 0 and computer_score < 17 :
        computer_cards.append(deal_card())
        computer_score = calculate_score(computer_cards)
        
        
    print(f"Your final hand:{user_cards},final score:{user_score}")
    print(f"Computer final hand:{computer_cards},computer final score:{computer_score}")
    print(compare(user_score,computer_score))

while input("Do you want to play a game of BlackJack? Type 'y' or 'n':") == "y":
    print("\n"*20)
    play_game()    