
import matplotlib.pyplot as plt


def midptellipse(rx, ry, xc, yc):

    if rx <= 0 or ry <= 0:
        print("Error: Radii must be positive integers.")
        return


    if rx > ry:
        major_axis = "X"
    elif ry > rx:
        major_axis = "Y"
    else:
        major_axis = "BOTH"


    x = 0
    y = ry

    d1 = (ry * ry) - (rx * rx * ry) + (0.25 * rx * rx)

    dx = 2 * ry * ry * x
    dy = 2 * rx * rx * y

    X = []
    Y = []


    def plot_points(x, y):
        X.extend([x + xc, -x + xc, x + xc, -x + xc])
        Y.extend([y + yc, y + yc, -y + yc, -y + yc])

    
    while dx < dy:

        plot_points(x, y)

        if d1 < 0:
            x += 1
            dx += 2 * ry * ry
            d1 += dx + ry * ry

        else:
            x += 1
            y -= 1

            dx += 2 * ry * ry
            dy -= 2 * rx * rx

            d1 += dx - dy + ry * ry


    d2 = (
        ry * ry * (x + 0.5) * (x + 0.5)
        + rx * rx * (y - 1) * (y - 1)
        - rx * rx * ry * ry
    )

    
    while y >= 0:

        plot_points(x, y)

        if d2 > 0:
            y -= 1
            dy -= 2 * rx * rx
            d2 += rx * rx - dy

        else:
            y -= 1
            x += 1

            dx += 2 * ry * ry
            dy -= 2 * rx * rx

            d2 += dx - dy + rx * rx


    plt.figure(figsize=(10, 8))

    plt.scatter(
        X, Y,
        s=12,
        color="royalblue",
        label="Ellipse Pixels",
        zorder=3
    )


    plt.scatter(
        xc, yc,
        s=100,
        color="red",
        label=f"Centre ({xc}, {yc})",
        zorder=5
    )


    if major_axis == "X":

        plt.plot(
            [xc - rx, xc + rx],
            [yc, yc],
            color="green",
            linewidth=2.5,
            label=f"Major Axis (X) = {rx}"
        )

        plt.plot(
            [xc, xc],
            [yc - ry, yc + ry],
            color="orange",
            linewidth=2.5,
            label=f"Minor Axis (Y) = {ry}"
        )

        title = "Midpoint Ellipse - X Axis is Major"

    elif major_axis == "Y":

        plt.plot(
            [xc, xc],
            [yc - ry, yc + ry],
            color="green",
            linewidth=2.5,
            label=f"Major Axis (Y) = {ry}"
        )

        plt.plot(
            [xc - rx, xc + rx],
            [yc, yc],
            color="orange",
            linewidth=2.5,
            label=f"Minor Axis (X) = {rx}"
        )

        title = "Midpoint Ellipse - Y Axis is Major"

    else:

        plt.plot(
            [xc - rx, xc + rx],
            [yc, yc],
            color="green",
            linewidth=2.5,
            label=f"Radius = {rx}"
        )

        plt.plot(
            [xc, xc],
            [yc - ry, yc + ry],
            color="orange",
            linewidth=2.5,
            label="Perpendicular Radius"
        )

        title = "Midpoint Ellipse - Circle"


    plt.axhline(0, color="black", linewidth=1)
    plt.axvline(0, color="black", linewidth=1)

    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")

    plt.title(title, fontsize=15)

    plt.grid(True, linestyle="--", alpha=0.5)

    plt.legend(loc="upper right", fontsize=9)

    plt.axis("equal")
    plt.show()



xc = int(input("Enter the x coordinate of the centre: "))
yc = int(input("Enter the y coordinate of the centre: "))

rx = int(input("Enter rx (radius along X-axis): "))
ry = int(input("Enter ry (radius along Y-axis): "))

if rx > ry:
    print("\nX-axis is the Major Axis")
    print("Y-axis is the Minor Axis")

elif ry > rx:
    print("\nY-axis is the Major Axis")
    print("X-axis is the Minor Axis")

elif rx == ry and rx > 0:
    print("\nrx = ry -> It is a Circle")

midptellipse(rx, ry, xc, yc)
