import random

num = random.randint(1, 100)
print(num)

mode = input("Enter which Mode do you want Easy or Hard? ").lower()

if mode == "easy":
    live = 10
elif mode == "hard":
    live = 5
else:
    print("Please enter either easy or hard")
    live = 0


def guess():
    global num, live
    guess_Number = int(input("Guess the Number: "))

    if guess_Number == num:
        print(f"Correct {num} was the answer")
        live = 0
    elif guess_Number > num:
        print("Too high")
        live -= 1
    elif guess_Number < num:
        print("Too low")
        live -= 1


while live > 0:
    guess()
    if live > 0:
        print(f"Lives left: {live}")

if live == 0:
    print(f"Game over. The number was {num}")