import random

gen=random.randint(1,100)

hum=int(input("Enter a number between 1-100:"))

if hum==gen:
    print("Congratulations You guess the number")

else:
    print("You guess wrong number")