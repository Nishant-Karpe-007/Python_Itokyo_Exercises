def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    try:
        c = a//b
    except ZeroDivisionError:
        print("Zero Division Error")
        return 7
    else:
        return c

def modulus(a,b):
    try:
        c = a%b
    except ZeroDivisionError:
        print("Zero Division Error")
        return 7
    else:
        return c
