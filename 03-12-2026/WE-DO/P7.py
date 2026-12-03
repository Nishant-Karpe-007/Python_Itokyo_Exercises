principle = int(input("Enter Principle : "))
rate = int(input("Enter Rate : "))
time = int(input("Enter time : "))
simple_interest = (principle*rate*time)/100

print(f"Simple Interest = ₹{simple_interest:^4.2f}")
