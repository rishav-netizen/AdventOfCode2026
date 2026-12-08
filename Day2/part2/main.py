def calculate_score(stream: str) -> int:
    total = 0
    cur = position["r"]
    for char in stream:
        nxt = position[char]
        distance = (nxt - cur) % 6
        if (not distance):
            distance = 6
        total += distance
        cur = nxt
    return total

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

freq = {
    "r" : 0,
    "o" : 0,
    "y" : 0,
    "g" : 0,
    "b" : 0,
    "v" : 0
}

for char in path:
    freq[char] += 1 

longest_path: str = ""
priority: str = "rvbgyo"
for char in priority:
    longest_path += freq[char] * char

print(longest_path)
print(calculate_score(longest_path))
file.close()