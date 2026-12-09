def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def multi(a,b):
    return a*b
def div(a,b):
    if (b==0):
        return "Cannot divide by zero"
    else:
        return a/b
while True:
    print("\n------SIMPLE CALCULATOR-------")
    print("1.Add")
    print("2.Subtract")
    print("3.Multiply")
    print("4.Divide")
    print("5.Exit")
    num1=float(input('Enter the first number :'))
    num2=float(input('Enter the second number:'))
    choice=int(input('Enter the choice       :'))
    if choice==1:
        print('Result=',add(num1,num2))
    elif choice==2:
        print('Result=',sub(num1,num2))
    elif choice==3:
        print('Result=',multi(num1,num2))
    elif choice==4:
        print('Result=',div(num1,num2))
    elif choice==5:
        print('Exiting the program.Thank you! ')
        break
    else:
        print('Invalid choice!!Please try again')

