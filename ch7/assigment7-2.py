# Use the file name mbox-short.txt as the file name
fname = input("Enter file name: ")
fhandle = open(fname)
count = 0
total = 0.0
for line in fhandle:
    if not line.startswith("X-DSPAM-Confidence:"):
        continue
    count = count + 1
    pchar   = line.find("0")
    if pchar == -1: continue
    number = line[pchar:]
    fnumber = float(number)
    total = total + fnumber


# print("Count:", count)
# print("Total:", total)
print("Average spam confidence:", total / count if count > 0 else 0)
