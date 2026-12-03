import matplotlib.pyplot as plt

points = []
for i in range(1, 4):
    x = float(input(f"Enter x{i}: "))
    y = float(input(f"Enter y{i}: "))
    z = float(input(f"Enter z{i}: "))
    points.append((x, y, z))


sx = float(input("Enter scaling factor along X: "))
sy = float(input("Enter scaling factor along Y: "))
sz = float(input("Enter scaling factor along Z: "))


scaled = []
for x, y, z in points:
    scaled.append((x * sx, y * sy, z * sz))


points.append(points[0])
scaled.append(scaled[0])


x, y, z = zip(*points)
xs, ys, zs = zip(*scaled)


fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot(x, y, z, 'bo-', label='Original')
ax.plot(xs, ys, zs, 'ro-', label='Scaled')

ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.set_zlabel('Z-axis')
ax.set_title('3D Triangle Scaling')
ax.legend()

plt.show()