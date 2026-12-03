import matplotlib.pyplot as plt
import numpy as np

n = int(input("Enter number of points: "))

points = []


for i in range(n):
    x = float(input(f"Enter x{i+1}: "))
    y = float(input(f"Enter y{i+1}: "))

    points.append([x, y, 1])


tx = float(input("Enter Tx: "))
ty = float(input("Enter Ty: "))


T = np.array([
    [1, 0, tx],
    [0, 1, ty],
    [0, 0, 1]
])


translated_points = []

for point in points:
    P = np.array(point).reshape(3, 1)

    P_new = T @ P

    translated_points.append([
        P_new[0][0],
        P_new[1][0]
    ])


x = [p[0] for p in points]
y = [p[1] for p in points]


x_new = [p[0] for p in translated_points]
y_new = [p[1] for p in translated_points]


x.append(x[0])
y.append(y[0])

x_new.append(x_new[0])
y_new.append(y_new[0])


plt.plot(x, y, marker='o', label="Original")
plt.plot(x_new, y_new, marker='o', label="Translated")

plt.axhline(0)
plt.axvline(0)

plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("2D Translation using Matrix")

plt.grid(True)
plt.legend()

plt.show()
