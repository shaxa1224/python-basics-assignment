import random

best_score = 0

while True:
    number = random.randint(1, 100)
    attempts = 7
    used = 0
    win = False

    print("\nNUMBER GUESSING GAME")
    print("Guess a number between 1 and 100")

    while attempts > 0:
        guess = int(input("Enter your guess: "))
        used += 1

        if guess == number:
            print("Correct! 🎉")
            print("You used", used, "attempt(s)")
            win = True

            if best_score == 0 or used < best_score:
                best_score = used

            break

        elif guess > number:
            print("Too High")
        else:
            print("Too Low")

        if abs(guess - number) <= 5:
            print("Hint: You are very close!")

        attempts -= 1
        print("Attempts remaining:", attempts)

    if not win:
        print("Game Over!")
        print("The correct number was:", number)

    print("Best Score:", best_score)

    again = input("Play again? (yes/no): ").lower()
    if again != "yes":
        break