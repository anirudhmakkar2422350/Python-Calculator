def add(a,b):
    return a+b

def sub(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    if b==0:
        return "Division by zero not possible"
    return a/b

history=[]

while True:

    num1=float(input("enter ur first number:"))
    num2=float(input("enter ur second number:"))
    operation=input("choose an operation:")

    if operation=="+":
        result=add(num1,num2)

    elif operation=="-":
        result=sub(num1,num2)

    elif operation=="*":
        result=multiply(num1,num2)

    elif operation=="/":
        result=divide(num1,num2)

    else:
        print("Invalid Operation")
        continue

    history.append(f"{num1} {operation} {num2} = {result}")

    choice=input("do u want another calculation? yes/no:")

    if choice.lower()!="yes":
        break

for items in history:
    print(items)
