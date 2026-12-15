label1 = "  Game   LAB "
label2 = "game lab"

tokens1 = label1.lower().split()
tokens2 = label2.lower().split()

is_equal = tokens1 == tokens2

print("Normalized Label 1:", " ".join(tokens1))
print("Normalized Label 2:", " ".join(tokens2))
print("Word count 1:", len(tokens1))
print("Word count 2:", len(tokens2))
print("Equal after normalization:", is_equal)
