file = open("../input.txt", "r")
freq = {}
for line in file:
    num = int(line.strip())
    freq[num] = freq.get(num, 0) + 1

freq = dict(sorted(freq.items(), key = lambda x: x[1], reverse=True))

max_result: int = 1
for key in list(freq.keys())[:3]:
    max_result *= key


min_result: int = 1
for key in list(freq.keys())[-1:-4:-1]:
    min_result *= key

print(f"PART1: Most freq three: {max_result}\nPART2: Least freq three: {min_result}\n")



file.close()