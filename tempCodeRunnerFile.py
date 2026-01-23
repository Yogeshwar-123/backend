guess=input("Guess a letter:").lower()
print(guess)
for letter in choice_word:
    if letter == guess:
        print("Right")
    else:
        print("Wrong")