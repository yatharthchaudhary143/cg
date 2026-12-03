
import math
import matplotlib.pyplot as plt


points = []
for i in range(1, 4):
    x = float(input(f"Enter x{i}: "))
    y = float(input(f"Enter y{i}: "))
    z = float(input(f"Enter z{i}: "))
    points.append((x, y, z))

print("1. Rotation about X-axis")
print("2. Rotation about Y-axis")
print("3. Rotation about Z-axis")
choice = int(input("Enter your choice: "))
angle = float(input("Enter rotation angle in degrees: "))

t = math.radians(angle)
c, s = math.cos(t), math.sin(t)


rotated = []
for x, y, z in points:
    if choice == 1:
        rotated.append((x, y*c - z*s, y*s + z*c))
    elif choice == 2:
        rotated.append((x*c + z*s, y, -x*s + z*c))
    elif choice == 3:
        rotated.append((x*c - y*s, x*s + y*c, z))
    else:
        print("Invalid choice")
        exit()


points.append(points[0])
rotated.append(rotated[0])


x, y, z = zip(*points)
xr, yr, zr = zip(*rotated)


fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot(x, y, z, 'bo-', label='Original')
ax.plot(xr, yr, zr, 'ro-', label='Rotated')

ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.set_zlabel('Z-axis')
ax.set_title('3D Triangle Rotation')
ax.legend()

plt.show()