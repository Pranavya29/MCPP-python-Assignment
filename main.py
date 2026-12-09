import mymath
while True:
    print("\n-----MYMATH MODULE------")
    print('1.Factorial')
    print('2.Check prime number')
    print('3.Reverse number')
    print('4.Exit')
    n=int(input('Enter the number:'))
    choice=int(input('Enter the choice:'))
    if choice==1:
        print('Factorial =', mymath.factorial(n))
    elif choice==2:
        if mymath.is_prime(n):
            print(n,'is a prime number')
        else:
            print(n,"is not a prime number")
    elif choice==3:
        print('Reverse number=',mymath.reverse_number(n))
    elif choice==4:
        print('Exiting the program')
    else:
        print('Invalid choice!')