def instructions(barcode: str) -> int:
    n = len(barcode)

    for length in range(1, n + 1):
        valid = True

        for offset in range(length):
            expected = None
            for i in range(offset, n, length):
                ch = barcode[i]
                if ch == '?':
                    continue
                if expected == None:
                    expected = ch
                elif ch != expected:
                    valid = False
                    break
            if not valid:
                break
        
        if valid:
            return length
    
    return n

file = open("../input.txt", "r")
total = 0
barcode = ""
for line in file:
    line = line.strip()
    barcode += line

total = instructions(barcode)

print(total)
file.close()