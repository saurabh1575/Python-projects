import random

easy_words = ["apple","train","tiger","money","india"]
medium_words = ["python","bottle","monkey","planet","laptop"]
hard_words = ["elephant","diamond","umbrella","computer","mountain"]


print("Welcome to the password gussing game ")
print("Choose a difficulty level: hard, easy,medium")

level = input("Enter the difficulty: ").lower()
if level == "easy":
    secret = random.choice(easy_words)
elif level == "medium":
    secret = random.choice(medium_words)
elif level == "hard":
    secret = random.choice(hard_words)
else:
    print("invelid choice and defaulting to easy level")
    secret = random.choice(easy_words)

attempts = 0
print("\nGuess the secret password")
while True:
    guess = input("enter your guess:").lower()
    attempts = attempts + 1

    if guess == secret:
        print(f"congratulations! you guessed it in {attempts}")
        break
    hint = "" 

    for i in range(len(secret)):
        if i < len(guess) and guess[i] == secret[i]:
            hint = hint + guess[i]

        else:
            hint = hint + "_"
    print("Hint:", hint)
print("game over")            