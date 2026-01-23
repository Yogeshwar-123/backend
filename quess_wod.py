import random

# from hangman_words import word_list
# from hangman_art import stages

lives = 6


word_list=["silver","gold","diamond"]
chosen_word=random.choice(word_list)
print(chosen_word)

placeholder=""
n=len(chosen_word)
for position in range(n):
    placeholder += "_ "
print(placeholder)


game_over=False
correct_letter=[]
while not game_over:
    guess=input("guess the word:").lower()
    
    display =""
    
    
    for letter in chosen_word:
        if letter == guess:
            display += letter
            correct_letter.append(guess)
        elif letter in correct_letter:
            display += letter
        else:
            display += "_"
    print(display)
    
    if guess not in chosen_word:
        lives -= 1
        if lives == 0:
            game_over=True
            print("You Lose")
    
    if "_" not in display:
        game_over=True
        print("You Win")
    print(lives)
            
