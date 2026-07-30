n = int(input())

bases = [2, 5]
facs = [[[0 for _ in range(n)] for __ in range(n)] for ___ in range(2)]
paths = [[[None for _ in range(n)] for __ in range(n)] for ___ in range(2)]
zero = (None, None)

def max_pow(x, n):
    if x == 0:
        return 0
    ct = 0
    while x % n == 0:
        ct += 1
        x //= n
    return ct

for r in range(n):
    row = [int(i) for i in input().split()]
    for c in range(n):
        if row[c] == 0:
            zero = (r, c)
        if r == 0 and c == 0:
            for i in range(2):
                facs[i][r][c] = max_pow(row[c], bases[i])
                paths[i][r][c] = None
        elif r == 0 and c > 0:
            for i in range(2):
                facs[i][r][c] = facs[i][r][c - 1] + max_pow(row[c], bases[i])
                paths[i][r][c] = True
        elif r > 0 and c == 0:
            for i in range(2):
                facs[i][r][c] = facs[i][r - 1][c] + max_pow(row[c], bases[i])
                paths[i][r][c] = False
        else:
            for i in range(2):
                p1 = facs[i][r][c - 1] + max_pow(row[c], bases[i])
                p2 = facs[i][r - 1][c] + max_pow(row[c], bases[i])
                if p1 < p2:
                    facs[i][r][c] = p1
                    paths[i][r][c] = True
                else:
                    facs[i][r][c] = p2
                    paths[i][r][c] = False

p = []
for i in range(2):
    path = []
    r, c = n - 1, n - 1
    while r > 0 or c > 0:
        path.append("R" if paths[i][r][c] else "D")
        if path[-1] == "R":
            c -= 1
        else:
            r -= 1
    p.append((facs[i][n - 1][n - 1], ''.join(reversed(path))))
if zero != (None, None):
    p.append((1, "D" * zero[0] + "R" * zero[1] + "D" * (n - 1 - zero[0]) + "R" * (n - 1 - zero[1])))
for obj in min(p):
    print(obj)