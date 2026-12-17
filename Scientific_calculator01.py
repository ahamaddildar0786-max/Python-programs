import math
while True:
    print("\n1. add")
    print("2. sub")
    print("3. mul")
    print("4. devide")
    print("5. power")
    print("6. squareroot")
    print("7. cuberoot")
    print("8. avg")
    print("9. invalide ")
    print("0. exite")
   
    choice = int(input("choose option: "))
    if choice==0:
        print("you exited!")
        break
    elif choice==1:
        print("#For addtion..")
        a = int(input("Enter first value : "))
        b = int(input("Enter second value : "))
        print("Addtion =",a+b)
    elif choice==2:
        print("#For minus..")
        a = int(input("Enter first value : "))
        b = int(input("Enter second value : "))
        print("Substraction =",a-b)
    elif choice==3:
        print("#For multi..")
        a = int(input("Enter first value : "))
        b = int(input("Enter second value : "))
        print("Multiplication =",a*b)
    elif choice==4:
        print("#For devision..")
        a = int(input("Enter first value : "))
        b = int(input("Enter second value : "))
        if b!=0:
            print("Divide =",float(a/b))
        else:
            print("cann't this devide")
    elif choice==5:
        print("#For power..")
        a = int(input("Enter first value : "))
        b = int(input("Enter second value : "))
        print("Power =",a**b)
    elif choice==6:
        print("#For squarerooot..")
        a = int(input("Enter a value : "))
        Q = math.sqrt(a)
        print("squareroot =",round(Q,3))
    elif choice==7:
        print("#For cuberoot..")
        a = int(input("Enter a value : "))
        Q = math.cbrt(a)
        print("cuberoot =",round(Q,3))
    elif choice==8:
        print("#For average..")
        a = int(input("Enter first value : "))
        b = int(input("Enter second value : "))
        avg = (a+b)/2
        print("Average =",avg)
    else:
        print("invalide choice")
        
