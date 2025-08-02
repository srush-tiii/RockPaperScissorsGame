'''1 rock-r 
-1 paper-p
0 scisors-s'''
import random
print("Choose s for Scissors, p for Paper, r for Rock" )
computer = random.choice([-1,1,0])
youstr = input("Enter your choice: ")
youdict={"p":1,  "r":-1,  "s":0}
reversedict= {1 :"Paper", -1 : "Rock", 0: "Scissors"}
you = youdict[youstr]

print(f"You choose {reversedict[you]}\nComputer choose {reversedict[computer]}")

if(computer == you):
    print("its a Draw")
else:
    if(computer == -1 and you == 1):
        print("You Win!")
    elif(computer == -1 and you== 0):
        print("You Lose!")
    elif(computer == 1 and you == -1):
        print("You Lose!")
    elif(computer == 1 and you== 0):
        print("You Win!")    
    elif(computer == 0 and you == -1):
        print("You Win!")
    elif(computer == 0 and you== -1):
        print("You Lose!")    

    else:
        print("Something went wrong")    
