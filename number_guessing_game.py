# A python Number Guessing game:
import random
import math

lower=int(input("enter lower bound:"))
upper=int(input("enter upper bound:"))

x=random.randint(lower,upper)
chance=round(math.log(upper-lower+1,2))
print("you have only",chance,"chances to guess the number")
count=0
while count<=chance:
 count+=1
 guess=int(input("enter a guess:"))
 if guess>x:
    print("your guess is too high!!")
 elif guess<x:
    print("your guess is too low")
 elif x==guess:
    print("congratulations you won!!")
    break
if count>chance:
    print("you were having only",chance,"chances!!")
    print("Better Luck Next Time!!")