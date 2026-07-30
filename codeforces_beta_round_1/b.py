n = int(input())
alph = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def rc_to_concat(rc):
    r, c = int(rc[rc.index("R") + 1:rc.index("C")]), int(rc[rc.index("C") + 1:])
    col = ""
    while c > 0:
        col = alph[(c - 1) % 26] + col
        c = (c - 1) // 26
    return f"{col}{r}"

def concat_to_rc(concat):
    c = 0
    while concat[0].isalpha():
        c *= 26
        c += alph.index(concat[0]) + 1
        concat = concat[1:]
    r = int(concat)
    return f"R{r}C{c}"

for _ in range(n):
    coord = input()
    if "R" in coord and "C" in coord and coord[1:coord.index("C")].isdigit() and coord[coord.index("C") + 1:].isdigit():
        print(rc_to_concat(coord))
    else:
        print(concat_to_rc(coord))