import random
num = random.randint(1, 10)
print("Welcome to the Number Guessing Game!")
tries = 0
while True:
    guess = int(input("Please guess a number between 1 and 10:"))
    tries += 1
    if guess == num:
        tries += 1
        print("Congratulations! You guessed the number correctly!")
        print(f"It took you {tries} tries.")
        break
    elif num < guess:
        print("Too Low! Try again.")
        tries += 1
    elif num > guess:
        print("Too High! Try again.")
        tries += 1
    else:
        tries += 1
        print("Too High! Try again.")