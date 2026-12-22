choice = int(input("Enter you choice ; "))

match(choice):
    case 1:
        print("New Ticket")
    case 2:
        print("Cancel ticket")
    case 3:
        print("View ticket")
    case _:
        print("Invalid choice")
