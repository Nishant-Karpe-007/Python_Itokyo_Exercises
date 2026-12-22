def operations(choice):
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    match choice:
        case 1:
            return a+b
        case 2:
            return a-b
        case 3:
            return a*b
        case 4:
            if b == 0:
                return "cannot be divided by zero"
            else:
                return a/b
        case 5:
            if b == 0:
                return "cannot be divided by zero"
            else:
                return a%b
        case _:
            return "Plaese enter valid choice"
