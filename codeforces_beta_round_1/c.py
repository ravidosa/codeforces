import math

ax, ay = map(float, input().split())
bx, by = map(float, input().split())
cx, cy = map(float, input().split())

a = math.sqrt((bx - cx) ** 2 + (by - cy) ** 2)
b = math.sqrt((ax - cx) ** 2 + (ay - cy) ** 2)
c = math.sqrt((ax - bx) ** 2 + (ay - by) ** 2)
s = (a + b + c) / 2
R = a * b * c / (4 * math.sqrt(s * (s - a) * (s - b) * (s - c)))
a_arc = math.asin(min(1.0, a / (2 * R)))
b_arc = math.asin(min(1.0, b / (2 * R)))
c_arc = math.asin(min(1.0, c / (2 * R)))

n = 0
close = lambda x: abs(x - round(x)) < 1e-5
for nn in range(3, 101):
    if close(a_arc * nn / math.pi) and close(b_arc * nn / math.pi) and close(c_arc * nn / math.pi):
        sa, sb, sc = round(a_arc * nn / math.pi), round(b_arc * nn / math.pi), round(c_arc * nn / math.pi)
        if sa + sb + sc == nn or (nn - sa) + sb + sc == nn or sa + (nn - sb) + sc == nn or sa + sb + (nn - sc) == nn:
            n = nn
            break
print(0.5 * n * R ** 2 * math.sin(2 * math.pi / n))
