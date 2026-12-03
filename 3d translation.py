import matplotlib.pyplot as plt

from mpl_toolkits.mplot3d import Axes3D

points = []
for i in range(1, 4):
    x = float(input(f"Enter x{i}: "))
    y = float(input(f"Enter y{i}: "))
    z = float(input(f"Enter z{i}: "))
    points.append((x, y, z))


tx = float(input("Enter translation along X: "))
ty = float(input("Enter translation along Y: "))
tz = float(input("Enter translation along Z: "))


translated = []
for x, y, z in points:
    translated.append((x + tx, y + ty, z + tz))


points.append(points[0])
translated.append(translated[0])


x, y, z = zip(*points)
xt, yt, zt = zip(*translated)


fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot(x, y, z, 'bo-', label='Original')
ax.plot(xt, yt, zt, 'ro-', label='Translated')

ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.set_zlabel('Z-axis')
ax.set_title('3D Triangle Translation')
ax.legend()

plt.show()