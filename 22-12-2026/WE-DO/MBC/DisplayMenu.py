def display_menu():

    print("**********************")
    print(" Menu Based Calculator ")
    print("**********************")
    print("1.Addition")
    print("2.Subtraction")
    print("3.Multiplication")
    print("4.Division")
    print("5.Modulus")
    print("6.Exit")
    try :
        choice = int(input("Enter the choice: "))

    except ValueError:
        print("Enter valid input")
        choice = 7
    else:
        print("The Option Entered is : ", choice)

    return choice
