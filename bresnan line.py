
import matplotlib.pyplot as plt
x1 = int(input("Enter starting coordinate x: "))
y1 = int(input("Enter starting coordinate y: "))
x2 = int(input("Enter ending coordinate x: "))
y2 = int(input("Enter ending coordinate y: "))
dx = x2 - x1
dy = y2 - y1
p = 2 * dy - dx
x = x1
y = y1
x_coords = []
y_coords = []
while x <= x2:
    x_coords.append(x)
    y_coords.append(y)
    if p < 0:
        p = p + 2 * dy
    else:
        p = p + 2 * dy - 2 * dx
        y = y + 1
    x = x + 1
print("Points of the line:")
for i in range(len(x_coords)):
    print("Point index = " + str(i) + " (" +
          str(x_coords[i]) + ", " + str(y_coords[i]) + ")")
plt.plot(x_coords, y_coords)
plt.title("Bresenham Line Drawing Algorithm")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.scatter(x1, y1, color='magenta', s=100)
plt.scatter(x2, y2, color='green', s=100)
plt.annotate(
    "(" + str(x1) + ", " + str(y1) + ")",
    (x1, y1),
    xytext=(8, 8),
    textcoords="offset points"
)
plt.annotate(
    "(" + str(x2) + ", " + str(y2) + ")",
    (x2, y2),
    xytext=(8, 8),
    textcoords="offset points"
)
a = int(input("Enter the no.of points to mark on graph: "))
i = 0
while i < a:
    j = int(input("Enter index of point to mark: "))
    plt.scatter(
        x_coords[j],
        y_coords[j],
        color='red',
        s=80
    )
    plt.annotate(
        "(" + str(x_coords[j]) + ", " + str(y_coords[j]) + ")",
        (x_coords[j], y_coords[j]),
        xytext=(8, -15),
        textcoords="offset points"
    )
    i += 1
plt.grid(True)
plt.show()
