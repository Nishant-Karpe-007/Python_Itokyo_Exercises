print("Hello")
list1= [1,2,3,4,5,6]
try:
    a = int(input("enter the first nubmer"))
    b = int(input("enter the second nubmer"))
    result = a/b
    print(list1[45])
except ZeroDivisionError:
    print("you have entered second arguement as 0")
except IndexError:
    print("Index to access th element is out fo range")
except ValueError:
    print("Enter the correct value")
else:
    print("no exception encountered")
finally:
    print("last statement in the finally block")
