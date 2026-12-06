""" --------Rock Paper Scissor Game--------"""

import random

choices =["Rock", "Paper", "Scissor"]

user_choice= input("Enter your choice (Rock, Paper, Scissor) :")

comp_choice=random.choice(choices)

print(f"User choice = {user_choice}, Computer choice = {comp_choice}")


if(user_choice==comp_choice):
    print("Mtach Tie !!")


elif(user_choice=="Rock"):
    if(comp_choice=="Paper"):
        print("Computer Won !!")
    else:
        print("You Won !!")


elif(user_choice=="Paper"):
    if(comp_choice=="Scissor"):
        print("Computer Won !!")
    else:
        print("You Won !!")


elif(user_choice=="Scissor"):
    if(comp_choice=="Rock"):
        print("Computer Won !!")
    else:
        print("You Won !!")

else:
    print("Enter correct Choice")