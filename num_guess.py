print("Enter the integer for the player to guess.")
target = int(input())
print("Enter your guess.")
guess = "none"
tries = 0
while guess != target:
    guess = int(input())
    if guess < target:
        print("Too low - try again:")
    elif guess > target:
        print("Too high - try again:")
    tries += 1
if tries > 1:
    print("You guessed it in", tries, "tries.")
else:
    print("You guessed it in 1 try.")