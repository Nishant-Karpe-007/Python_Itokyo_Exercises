age = int(input("Enter age: "))
badge = int (input("Enter badge number (0 or 1): "))

if badge == 0:
    print("Badge required")
elif badge == 1 :
    if age >= 18 :
        print("Access granted")
    else :
        print("Age requirement not met")
