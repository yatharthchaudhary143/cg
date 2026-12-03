import matplotlib.pyplot as plt

points = []
for i in range(1, 4):
    x = float(input(f"Enter x{i}: "))
    y = float(input(f"Enter y{i}: "))
    points.append((x, y))

print("1. Reflection about X-axis")
print("2. Reflection about Y-axis")
print("3. Reflection about origin")
choice = int(input("Enter your choice: "))


reflected = []
for x, y in points:
    if choice == 1:
        reflected.append((x, -y))
    elif choice == 2:
        reflected.append((-x, y))
    elif choice == 3:
        reflected.append((-x, -y))
    else:
        print("Invalid choice")
        exit()


points.append(points[0])
reflected.append(reflected[0])


plt.plot([p[0] for p in points],
         [p[1] for p in points], 'bo-', label="Original")

plt.plot([p[0] for p in reflected],
         [p[1] for p in reflected], 'ro-', label="Reflected")

plt.axhline(0, color='black')
plt.axvline(0, color='black')
plt.grid(True)
plt.axis('equal')
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("2D Triangle Reflection")
plt.legend()
plt.show()

