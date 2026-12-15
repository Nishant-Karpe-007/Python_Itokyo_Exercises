message = input("Enter a message: ")

letters = 0
digits = 0
spaces = 0
other_symbols = 0

for ch in message:
    if ch.isalpha():
        letters += 1
    elif ch.isdigit():
        digits += 1
    elif ch == " ":
        spaces += 1
    else:
        other_symbols += 1

without_spaces = message.replace(" ", "")

print("Letters:", letters)
print("Digits:", digits)
print("Spaces:", spaces)
print("Other symbols:", other_symbols)
print("Message without spaces:", without_spaces)
