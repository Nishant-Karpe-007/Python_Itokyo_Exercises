temp = float(input("Enter the Room temperature: "))

if temp < 20.0:
    print("Cool")
elif temp >= 20.0 and temp <= 26.0:
    print("Comfortable")
elif temp > 26.0:
    print("Warm")
