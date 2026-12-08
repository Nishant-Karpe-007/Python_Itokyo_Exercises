number1 = int(input("enter the i range: "))
number2 = int(input("enter the j range: "))

for i in range(1,number1):
    for j in range(1,number2):
        if(i!=j):
            print(f"({i},{j})",end=(""))
        else:
            print("     ",end=(""))
    print()
