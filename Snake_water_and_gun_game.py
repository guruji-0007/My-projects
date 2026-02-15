import random

'''
1 for Snake
-1 for water
0 for gun

'''

computer = random_number = random.choice([-1 , 0, 1])

youstr = input("Enter your choice: ")
youDict = {"s" :1, "w" : -1, "g" :0 }
reversedict = {1: "Snake", -1: "Water",0: "Gun"}

you = youDict[youstr]

print(f"you chose {reversedict[you]}\ncomputer chose {reversedict[computer]}")

if(computer==you):
    print("It's a draw")


else:

    if(computer ==-1 and you ==1):
        print("You Win!")

    elif(computer ==-1 and you ==0):
        print("You Lose!")

    elif(computer ==1 and you ==-1):
        print("You Lose!")

    elif(computer ==1 and you ==0):
        print("You Win!")

    elif(computer ==0 and you ==-1):
        print("You Win!")

    elif(computer ==0 and you ==1):
        print("You Lose!")

    else:
        print("Something went wrong")



#Resourse code of snake,water and gun game in form of python

