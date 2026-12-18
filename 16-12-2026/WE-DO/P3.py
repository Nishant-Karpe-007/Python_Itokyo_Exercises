list1 = [1,2,3,4,5,6,7,8,9]

even = []
odd = []

for x in list1:
    if x % 2 == 0:
        even.append(x)
    else:
        odd.append(x)

print(list1)
print(even)
print(odd)
