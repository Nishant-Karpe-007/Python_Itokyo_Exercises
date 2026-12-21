fileHandle = open("Input2.txt","r")
writeModeFile = open("Output3.txt","w")
try:
    lines = fileHandle.read()
    print(lines)

    writeModeFile.write(lines);
