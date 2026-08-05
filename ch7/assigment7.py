# Use words.txt as the file name
fname = input("Enter file name: ")
fhandle = open(fname)
for line in fhandle:
    line = line.rstrip()
    line = line.upper()
    print(line)

