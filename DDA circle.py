import matplotlib.pyplot as plt
import math
x_c = int(input("Enter the x-coordinate of the center: "))
y_c = int(input("Enter the y-coordinate of the center: "))
radius = int(input("Enter the radius of the circle: "))
theta = 0
x_coords = []
y_coords = []
p = 0
while(theta <= 2 * math.pi):
    x = x_c + radius * math.cos(theta)
    y = y_c + radius * math.sin(theta)
    print(f"Point on circle: ({x}, {y})")
    x_coords.append(x)
    y_coords.append(y)
    p += 1
    theta += 0.001
print(f"Total points generated: {p}")
a = int(input("Enter the number of points to plot: "))
i = 0
plt.plot(x_coords, y_coords, color='magenta')
plt.title("Circle using DDA Algorithm")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.axis('equal')
plt.grid()
while(a > i):
    j = int(input(
        "Enter the index of the point to plot (0 to {}): "
        .format(len(x_coords)-1)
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
    x_c,
    y_c,
    color='red',
    label='Center'
)
plt.legend()
plt.show()
