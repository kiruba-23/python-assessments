import math
num=float(input("Enter a number:"))
print(math.sqrt(num))
print(math.floor(num))
print(math.ceil(num))
print(math.factorial(math.floor(num)))

import random

Actualnumber = random.randint(1, 50)

while True:
    number = int(input("Enter your guessing number: "))
    if number<=50:

      if number > Actualnumber:
        print("Too High")

      elif number < Actualnumber:
        print("Too Low")

      else:
        print("Your guessing number is correct!")
        break
    else:
        print("Please enter a number between 1 to 50")

import datetime

dob = input("Enter your date of birth (DD-MM-YYYY): ")

birthdate = datetime.datetime.strptime(dob, "%d-%m-%Y").date()

today = datetime.date.today()

age = today.year - birthdate.year


print("Your date of birth is:", birthdate)
print("Your age in years is:", age)