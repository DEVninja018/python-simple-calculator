def add(n1,n2):
    return n1+n2

def sub(n1,n2):
    return n1-n2

def mul(n1,n2):
    return n1*n2

def div(n1,n2):
    if n2==0:
        return "Error:Division by zero not allowed"
    return n1/n2

print("Select your operation - \n"
      "1. ADD\n"
      "2. SUBTRACT\n"
        "3. MULTIPLY\n"
         "4. DIVIDE\n"
         "Enter your choice (1-4): ")

sel=int(input("Enter your choice:"))
num1=float(input("Enter first number:"))
num2=float(input("enter seconf number:"))

if sel==1:
    print(f"{num1}+{num2}={add(num1,num2)}")
elif sel==2:
    print(f"{num1}-{num2}={sub(num1,num2)}")
elif sel==3:
    print(f"{num1}*{num2}={mul(num1,num2)}")
elif sel==4:
    print(f"{num1}/{num2}={div(num1,num2)}")
else:
    print("Invalid input")