scores = [70, -1, 90, 70, 90, 101, 85]

for x in scores:
    if x < 0:
        scores.remove(x)
print(scores)
scores.sort()
print(scores[-1])
print(scores[-2])
