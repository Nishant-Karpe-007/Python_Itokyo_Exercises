with open("students.txt","w") as f:
    f.write("Arul\n")
    f.write("Kumar\n")
    f.write("Ravi\n")

with open("students.txt","r") as f:
    data=f.read()
    print(data)
