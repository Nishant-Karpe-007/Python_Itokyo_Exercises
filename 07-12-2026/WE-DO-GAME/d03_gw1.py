for j in range(1, 46):
    for i in range(1, 211):
        if j == 1 or j == 45:
            print("-", end="")
        elif i == 1 or i == 210 or i == 140 or i == 170:
            print("|", end="")
        else:
            print(" ", end="")
    print()
