import random
random_number = random.randint(1, 100)
a=-1
guess=1
while(a!=random_number):
    a=int(input("Guess a nummber between 1 and 100:"))
    if(a>random_number):
        print("Lower number please")
        guess+=1
    elif(a<random_number):
        print("Higher number please")
        guess+=1

print(f"You have guessed the number {random_number} in {guess} attempts")