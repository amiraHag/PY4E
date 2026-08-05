fname = input("Enter file:")
if len(fname) < 1:
    fname = "mbox-short.txt"
handle = open(fname)

dict = dict()
for line in handle:
    if line.startswith("From "):
        line = line.rstrip()
        words = line.split()
        time = words[5]
        hour = time.split(":")[0]
        dict[hour] = dict.get(hour, 0) + 1
lst = list()
for val,key in dict.items():      
    lst.append((val,key))
lst.sort()
for key,val in lst:
    print(key,val) 