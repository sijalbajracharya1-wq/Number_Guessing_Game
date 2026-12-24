import random

gen=random.randint(1,100)

hum=int(input("Enter a number between 1-100:"))

if hum==gen:
    print("Congratulations You guess the number")

elif(hum>gen):
    print("You guess Too high number")

elif(hum<gen):
    print("You guess Too low number")