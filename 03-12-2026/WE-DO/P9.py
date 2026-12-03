name1 = input("Enter name 1 : ")
mark1 = float(input("Enter marks : "))
name2 = input("Enter name 2 : ")
mark2 = float(input("Enter marks : "))

print(f"{'Name':<10}{'Mark':>10}")
print("-" * 20)
print(f"{name1:<10}{mark1:>10.2f}")
print(f"{name2:<10}{mark2:>10.2f}")
