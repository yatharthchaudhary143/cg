
import matplotlib.pyplot as plt
import math
x1 = int(input("Enter x-coordinate of starting point: "))
y1 = int(input("Enter y-coordinate of starting point: "))
x2 = int(input("Enter x-coordinate of ending point: "))
y2 = int(input("Enter y-coordinate of ending point: "))
dx = x2 - x1
dy = y2 - y1
steps = max(abs(dx), abs(dy))
x_inc = dx / steps
y_inc = dy / steps
x_coords = []
y_coords = []
x = x1
y = y1
p = 0
for i in range(steps + 1):
    print(f"Point on line: ({x:.2f}, {y:.2f})")
    x_coords.append(x)
    y_coords.append(y)
    p += 1
    x = x + x_inc
    y = y + y_inc
print(f"Total points generated: {p}")
a = int(input("Enter the number of points to plot: "))
i = 0
plt.plot(x_coords, y_coords, color='magenta')
plt.title("Line using DDA Algorithm")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid()
plt.axis('equal')
while i < a:
    j = int(input(
        "Enter the index of the point to plot (0 to {}): "
        .format(len(x_coords) - 1)
    ))
    plt.scatter(
        x_coords[j],
        y_coords[j],
        color='blue'
    )
    plt.annotate(
        f"({x_coords[j]:.2f}, {y_coords[j]:.2f})",
        (x_coords[j], y_coords[j]),
        xytext=(5, 5),
        textcoords="offset points"
    )
    i += 1
plt.scatter(
    x1,
    y1,
    color='green',
    label='Start Point'
)
plt.scatter(
    x2,
    y2,
    color='red',
    label='End Point'
)
plt.legend()
plt.show()
