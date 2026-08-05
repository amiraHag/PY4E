fname = input("Enter file name: ")
fhandle = open(fname)
lst = list()
for line in fhandle:
    line = line.rstrip()
    words = line.split()
    for word in words:
        if word not in lst:
            lst.append(word)
lst.sort()
print(lst)
