import random

option=["Rock","Paper","Scissors"]

user_choice=input("Enter your choice (Rock,Paper,Scissors):\n")

computer_choice=random.choice(option)

print(f"You chose {user_choice}")
print(f"Computer chose {computer_choice}")

if user_choice==computer_choice:
    print("Its a tie")
elif user_choice=="Rock" and computer_choice=="Scissors":
    print("You win")
elif user_choice=="Paper" and computer_choice=="Rock":
    print("You win")
elif user_choice=="Scissors" and computer_choice=="Paper":
    print("You win")
else:
    print("Computer win!!!!")