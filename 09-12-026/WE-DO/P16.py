operand = input("Enter the Operation : ")
num1 = int(input("Enter number 1 : "))
num2 = int(input("Enter number 2 : "))

match(operand):
    case "+":
        print(num1+num2)
    case "-":
        print(num1 - num2)
    case "*":
        print(num1*num2)
    case "/":
        if(num2==0):
            print("Cannot divide by zero")
        else:
            print(num1/num2)
    case "%":
        if(num2==0):
            print("Cannot divide by zero")
        else:
            print(num1%num2)
    case _:
        print("invalid operator")
