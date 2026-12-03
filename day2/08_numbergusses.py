#Number guessing game: secret number 7 rakho. Jab tak user sahi guess na kare, poochte raho. Aakhir mein batao kitni attempts lagin.\

secret = 7
attempts = 0

while True:
    guess = int(input("Guess the number: "))
    attempts += 1

    if guess == secret:
        print("Correct! You guessed it in", attempts, "attempts")
        break
    elif guess < secret:
        print("Too low, try again")
    else:
        print("Too high, try again")