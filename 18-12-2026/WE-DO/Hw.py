def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    try:
        return a/b
    except ZeroDivisionError:
        return "Error: division by zero"

def modulus(a,b):
    try:
        return a%b
    except ZeroDivisionError:
        return "Error: modulus by zero"

def show_menu():
    print("\n===== CALCULATOR =====")
    print("1.Addition")
    print("2.Subtraction")
    print("3.Multiplication")
    print("4.Division")
    print("5.Modulus")
    print("6.Exit")

def get_numbers():
    a=float(input("Enter first number: "))
    b=float(input("Enter second number: "))
    return a,b

def main():
    while True:
        show_menu()
        try:
            choice=int(input("Enter your choice(1-6): "))
            if choice==6:
                print("Goodbye!")
                break
            if choice<1 or choice>5:
                print("Invalid choice, select 1-6")
                continue
            a,b=get_numbers()
            match choice:
                case 1:
                    result=add(a,b)
                case 2:
                    result=subtract(a,b)
                case 3:
                    result=multiply(a,b)
                case 4:
                    result=divide(a,b)
                case 5:
                    result=modulus(a,b)
            print("Result:",result)
        except ValueError:
            print("Invalid input, please enter numbers only")
        except KeyboardInterrupt:
            print("\nExiting calculator")
            break

main()
