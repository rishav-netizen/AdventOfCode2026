from collections import Counter
file = open("../input.txt",  "r")

path: str = ""
for char in file:
    path = char

position = {
    "r" : 0,
    "o" : 1,
    "y" : 2,
    "g" : 3,
    "b" : 4,
    "v" : 5
}


total = 0
cur = position["r"]

for char in path:
    nxt = position[char]
    distance = (nxt - cur) % 6
    if (not distance):
        distance = 6
    total += distance
    cur = nxt

print(total)


file.close()



"""
r 0 
o 1
y 2
g 3
b 4
v 5

obbvb = 16
"""