
# # rock,paper,scissor game:
import random
compcount=0
count=0
print("ROCK PAPER SCISSOR GAME".center(50,'*'))
while count<=3 or compcount<=3:
 print(" 1:ROCK\n 2:PAPER\n 3:SCISSOR\n 4.Exit")
 print('*'*50)
 choice=int(input("User choice:"))
 while choice>4 and choice<1:
    choice=int(input("enter a valid choice!!"))
 if choice==4:
    print("you are now out of game!!")
    break
 compchoice=random.randint(1,3)
 print("Now its computer's turn!!")
 print("Computer choice:",compchoice)

 if choice==compchoice:
    print("this game is tie!!")

 if choice==1 and compchoice==2:
    print("paper won")
    compcount+=1
    print("Computer Score:",compcount)

 if choice==1 and compchoice==3:
    print("rock won")
    count+=1
    print("User score:",count)

 if choice==2 and compchoice==1:
    print("paper won")
    count+=1
    print("User score:",count)

 if choice==2 and compchoice==3:
    print("scissor won")
    compcount+=1
    print("Computer Score:",compcount)

 if choice==3 and compchoice==1:
    print("rock won")
    compcount+=1
    print("Computer Score:",compcount)

 if choice==3 and compchoice==2:
    print("scissor won")
    count+=1 
    print("User score:",count)
 print('*'*50)

print('*'*50)
while True:
 if count>compcount: 
    print("you won!!")
 elif compcount>count: 
    print("computer won!!")
 elif count==compcount:
    print("DRAW!!")
 print("thanks for playing!")
 break