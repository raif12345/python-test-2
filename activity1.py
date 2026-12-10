def add (a,b):
    return a + b
def subtract (a,b):
    return a - b
def multiply (a,b):
    return a * b
def divide (a,b):
    if b == 0:
        return None
    return a / b
def calc():
    op = input("choose your operation (+,-,*,/):")[0]
    if op not in ("+","-","*","/"):
        print ("invalid")
        return
    try:
        x = float(input("enter first no. :"))
        y = float(input("enter second no. :"))
        if op == "+":
            ans = add(x,y)
        elif op == "-":
            ans = subtract(x,y)
        elif op == "*":
            ans = multiply(x,y)
        elif op == "/":
            ans = divide(x,y)
            if ans is None :
                print("Error: cannot divide by 0")
                return
        print("Result :", ans)
    except ValueError:
        print("Error: please enter valid numbers")
calc()                            