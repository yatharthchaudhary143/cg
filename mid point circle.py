
import matplotlib.pyplot as plt
xc = int(input("Enter x-coordinate of center: "))
yc = int(input("Enter y-coordinate of center: "))
r = int(input("Enter radius: "))
x = 0
y = r
p = 1 - r
points = []
while x <= y:
    symmetric_points = [
        (xc + x, yc + y),
        (xc - x, yc + y),
        (xc + x, yc - y),
        (xc - x, yc - y),
        (xc + y, yc + x),
        (xc - y, yc + x),
        (xc + y, yc - x),
        (xc - y, yc - x)
    ]
    for point in symmetric_points:
        if point not in points:
            points.append(point)
    print("x =", x, "y =", y, "p =", p)
    if p < 0:
        p = p + 2 * x + 1
    else:
        p = p + 2 * (x - y) + 1
        y = y - 1
    x = x + 1
x_points = [point[0] for point in points]
y_points = [point[1] for point in points]
plt.scatter(
    x_points,
    y_points,
    s=15,
    color="blue",
    label="Circle Points"
)
plt.scatter(
    xc,
    yc,
    s=100,
    marker="o",
    color="red",
    label=f"Center ({xc},{yc})"
)
for x_point, y_point in points:
    plt.annotate(
        f"({x_point},{y_point})",
        (x_point, y_point),
        xytext=(5, 5),
        textcoords="offset points",
        fontsize=6
    )
plt.title("Mid-Point Circle Drawing Algorithm")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid()
plt.axis("equal")
plt.legend()
plt.show()
