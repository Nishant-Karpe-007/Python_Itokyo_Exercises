str = input("Enter a string : ")
vowels = set("aeiou")
vowel_count = 0
consonant_count = 0

for x in str.lower():
    if x.isalpha():
        if x in vowels:
            vowel_count += 1
        else:
            consonant_count += 1
print("Vowels: ", vowel_count)
print("Consonants: ",consonant_count)
