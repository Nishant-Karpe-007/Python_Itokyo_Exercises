total = 0
while (True):
    value = int(input("Enter the readings: "))
    if(value==0):
        break
    elif (value<0):
        continue
    else:
        total = total + value
        print("Accepted")
print(f"Total: {total}")
