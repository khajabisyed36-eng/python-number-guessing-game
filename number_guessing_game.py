import random
secret_number = random.randint(1,100)
print("Welcome to number guessing game!!")
guess = 0
attempts = 0
while guess != sceret_number:
  guess = int(input("Guess a number between 1 and 100: "))
  attempts += 1
  if guess < secret_number:
    print("To Low! Try Again.")
  elif guess > secret_number:
    print("To High! Try Again.")
  else:
    print("Congratulations! you wooonn!!")
    print("Total Attempts",+attempts)
