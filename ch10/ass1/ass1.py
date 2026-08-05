import re

handle = open('regex_sum_2406918.txt')
numList = list()

for line in handle:
    line = line.rstrip()
    stuff = re.findall('[0-9]+',line)
    if len(stuff) != 0:
        for num in stuff:
            num = float(num)
            numList.append(num)


print( sum(numList) )