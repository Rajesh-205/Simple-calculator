def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    if b == 0:
        return "Zero Division Error"
    return a/b

def calc():
    print("|| WELCOME TO CALCULATOR ||")
    while True:
        operation = int(input("1.Addition\n2.Subtraction\n3.Multiplication\n4.Division\n5.Exit\n"))

        if operation not in [1,2,3,4]:
            print("Thanks for using this Calculator :)")
            break
        num1 = float(input("Enter first number :"))
        num2 = float(input("Enter second number :"))

        if operation == 1:
            result = add(num1,num2)
        elif operation == 2:
            result = sub(num1,num2)
        elif operation == 3:
            result = mul(num1,num2)
        elif operation == 4:
            result = div(num1,num2)
        
        print("Result is :",result)

        choice = input("U wanna perform another operation (y/n) : ").lower()
        if choice != "y" :
            print("Thanks for using this Calculator :)")
            break

calc()
