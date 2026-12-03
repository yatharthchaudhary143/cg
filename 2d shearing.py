import matplotlib.pyplot as plt

points = []
for i in range(1, 4):
    x = float(input(f"Enter x{i}: "))
    y = float(input(f"Enter y{i}: "))
    points.append((x, y))

print("1. X-shear")
print("2. Y-shear")
choice = int(input("Enter your choice: "))

sh = float(input("Enter shear factor: "))


sheared = []
for x, y in points:
    if choice == 1:
        sheared.append((x + sh * y, y))
    elif choice == 2:
        sheared.append((x, y + sh * x))
    else:
        print("Invalid choice")
        exit()


points.append(points[0])
sheared.append(sheared[0])


plt.plot([p[0] for p in points],
         [p[1] for p in points], 'bo-', label="Original")


plt.plot([p[0] for p in sheared],
         [p[1] for p in sheared], 'ro-', label="Sheared")

plt.axhline(0, color='black')
plt.axvline(0, color='black')
plt.grid(True)
plt.axis('equal')
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("2D Triangle Shearing")
plt.legend()
plt.show()