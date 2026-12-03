import math
import matplotlib.pyplot as plt


x1 = float(input("Enter x1: "))
y1 = float(input("Enter y1: "))

x2 = float(input("Enter x2: "))
y2 = float(input("Enter y2: "))

x3 = float(input("Enter x3: "))
y3 = float(input("Enter y3: "))

angle = float(input("Enter rotation angle: "))
t = math.radians(angle)

points = [(x1, y1), (x2, y2), (x3, y3)]


rotated = []
for x, y in points:
    xr = x * math.cos(t) - y * math.sin(t)
    yr = x * math.sin(t) + y * math.cos(t)
    rotated.append((xr, yr))

points.append(points[0])
rotated.append(rotated[0])


plt.plot([p[0] for p in points],
         [p[1] for p in points], 'bo-', label="Original")


plt.plot([p[0] for p in rotated],
         [p[1] for p in rotated], 'ro-', label="Rotated")

plt.axhline(0, color='black')
plt.axvline(0, color='black')
plt.grid(True)
plt.axis('equal')
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("2D Triangle Rotation")
plt.legend()
plt.show()