fname = input("Enter file name: ")
if len(fname) < 1:
    fname = "mbox-short.txt"
fhandle = open(fname)

senders = dict()

for line in fhandle:
    line = line.rstrip()
    if line.startswith("From "):
        words = line.split()
        senders[words[1]] = senders.get(words[1], 0) + 1

highest = None
personal = None
for sender in senders:
    if highest is None or senders[sender] > highest:
        highest = senders[sender]
        personal = sender

print(personal, highest)
