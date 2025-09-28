import random

random_number = random.randint(1, 100)

user_number = int(input("Please choose a number between 1 and 100: "))
if user_number == random_number:
    print("You got it!")

else:
    print("Too bad, my number was:",random_number)


