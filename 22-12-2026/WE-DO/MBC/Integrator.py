import Operations
import DisplayMenu
import DisplayResult

while True:
    choice = DisplayMenu.display_menu()
    if choice > 0 and choice < 6 :
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        match choice:
            case 1:
                result=Operations.add(a,b)
            case 2:
                result=Operations.subtract(a,b)
            case 3:
                result=Operations.multiply(a,b)
            case 4:
                result=Operations.divide(a,b)
            case 5:
                result=Operations.modulus(a,b)
            case 6:
                break
        DisplayResult.Displayresult(result)
    else:
        continue
