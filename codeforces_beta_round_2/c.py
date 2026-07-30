import math

ax, ay, ar = map(int, input().split())
bx, by, br = map(int, input().split())
cx, cy, cr = map(int, input().split())
EPS = 1e-5

dist = lambda x1, y1, x2, y2: math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)

def equi_angle(x1, y1, r1, x2, y2, r2):
    if abs(r1 - r2) < EPS:
        a = 2 * (x2 - x1)
        b = 2 * (y2 - y1)
        c = x1 ** 2 - x2 ** 2 + y1 ** 2 - y2 ** 2
        return ("line", a, b, c)
    else:
        k = (r1 / r2) ** 2
        x = (k * x2 - x1) / (k - 1)
        y = (k * y2 - y1) / (k - 1)
        r = math.sqrt(x**2 + y**2 - (k*(x2**2 + y2**2) - (x1**2 + y1**2)) / (k - 1))
        return ("circle", x, y, r)

def intersect(s1, s2):
    if s1[0] == "line" and s2[0] == "line":
        _, a1, b1, c1 = s1
        _, a2, b2, c2 = s2
        det = a1 * b2 - a2 * b1
        if abs(det) < EPS:
            return []
        else:
            x = (-c1 * b2 + c2 * b1) / det
            y = (-c2 * a1 + c1 * a2) / det
            return [(x, y)]
    if s1[0] == "circle" and s2[0] == "circle":
        _, x1, y1, r1 = s1
        _, x2, y2, r2 = s2
        d = dist(x1, y1, x2, y2)
        if d < EPS or d > r1 + r2 + EPS or d < abs(r1 - r2) - EPS:
            return []
        a = (r1 ** 2 - r2 ** 2 + d ** 2) / (2 * d)
        h = math.sqrt(max(0, r1 ** 2 - a ** 2))
        mx, my = x1 + a / d * (x2 - x1), y1 + a / d * (y2 - y1)
        if h < EPS:
            return [(mx, my)]
        dx, dy = h / d * (y2 - y1), h / d * (x2 - x1)
        return [(mx + dx, my - dy), (mx - dx, my + dy)]
    else:
        if s1[0] == "circle":
            s1, s2 = s2, s1
        _, a, b, c = s1
        _, x, y, r = s2
        d = abs(a * x + b * y + c) / math.sqrt(a ** 2 + b ** 2)
        if d > r + EPS:
            return []
        fx = x - a * (a * x + b * y + c) / (a ** 2 + b ** 2)
        fy = y - b * (a * x + b * y + c) / (a ** 2 + b ** 2)
        if d > r - EPS:
            return [(fx, fy)]
        t = math.sqrt(r ** 2 - d ** 2) / math.sqrt(a ** 2 + b ** 2)
        return [(fx + t * b, fy - t * a), (fx - t * b, fy + t * a)]

s1 = equi_angle(ax, ay, ar, bx, by, br)
s2 = equi_angle(ax, ay, ar, cx, cy, cr)
points = intersect(s1, s2)

best, best_angle = None, -1
for px, py in points:
    da = dist(px, py, ax, ay)
    db = dist(px, py, bx, by)
    dc = dist(px, py, cx, cy)
    if da < ar - EPS or db < br - EPS or dc < cr - EPS:
        continue
    ratios = [ar / da, br / db, cr / dc]
    if abs(ratios[0] - ratios[1]) > EPS or abs(ratios[0] - ratios[2]) > EPS:
        continue
    if ratios[0] > best_angle:
        best_angle = ratios[0]
        best = (px, py)
if best:
    print(f"{best[0]:.5f} {best[1]:.5f}")