# guess.py

import random

number = random.randint(1, 100)

while True:
    try:
        guess = int(input("Guess a number between 1 and 100: "))
    except:
        continue

    if guess < number:
        print("Too small!")
    elif guess > number:
        print("Too large!")
    else:
        print("Correct!")
        break
