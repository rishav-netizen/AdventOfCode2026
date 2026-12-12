from collections import deque

# definition the function of all the buttons
def append(x: int, A: int) -> int:
    if x == 0:
        return A
    return int(str(x) + str(A))

def multiply(x: int, A: int) -> int:
    return x * A

def divide(x: int, A: int) -> int:
    return x // A

# no such thing as reference, so i cant iterate and replace like i could in cpp
def replace(x: int, A: int, B: int) -> int:
    return int(str(x).replace(str(A), str(B)))

def octal(x: int) -> int:
    return int(oct(x)[2:])

def bksp(x: int) -> int:
    return x // 10

# lambda is kinda like inline function
def make_button(token: str): 
    inner: str = token[1 : -1]
    if (inner == "bksp"):
        return lambda x: bksp(x)
    if (inner == "oct"):
        return lambda x: octal(x)
    if (inner[0] == '/'):
        a: int = int(inner[1:])
        return lambda x, A = a: divide(x, A)
    if (inner[0] == '*'):
        a: int = int(inner[1:])
        return lambda x, A = a: multiply(x, A)
    if ("->" in inner):
        A, B = map(int, inner.split("->"))
        return lambda x, y = A, z = B: replace(x, y, z)
    else:
        A = int(inner)
        return lambda x, y = A: append(x, y)


MAX_LIMIT = 9999 # limit as mentioned in the question

# using the limit threshold to button application to each value
def apply_bounded(val: int, btn_func) -> int:
    nxt = btn_func(val)
    if (nxt < 0 or nxt > MAX_LIMIT):
        return val
    return nxt

# could've just used a string here, but eh, file's cool anyway
file = open("../input.txt", "r")
for line in file:
    raw_buttons = line.strip().split()
file.close()

# all the lambda's function calls
buttons = [make_button(tok) for tok in raw_buttons]

# cuz we start from 0 on the mircrowave's display
seen: set[int] = {0} 
queue: deque[int] = deque([0])

# bfs but we use queue cuz we can use any amount of button clicks not just three so we have to go until the limit
while queue:
    cur = queue.popleft()
    for btn in buttons:
        nxt = apply_bounded(cur, btn)
        if nxt not in seen:
            seen.add(nxt)
            queue.append(nxt)

# we needed sum as mentioned in problem
print(sum(seen)) 
