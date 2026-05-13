import random
numbers = list(range(1, 21))
secret = random.choice(numbers)
guesses = []

print("Guess the number between 1 and 20!")

while True:
    guess = int(input("Enter your guess: "))
    guesses.append(guess)

    if guess == secret:
        print(f"Correct! Total attempts: {len(guesses)}")
        break
    elif guess < secret:
        print("Too low!")
    else:
        print("Too high!")
