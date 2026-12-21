with open("21-12-2026/WE-DO/students.txt") as filehandle:
    fline = filehandle.readline()
    sline = filehandle.readline()
    print(fline,end="")
    print(sline,end="")
    filehandle.close()
