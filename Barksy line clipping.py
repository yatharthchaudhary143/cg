import matplotlib.pyplot as plt

def liang_barsky(x_min, y_min, x_max, y_max, x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1

    p = [-dx, dx, -dy, dy]
    q = [x1 - x_min, x_max - x1, y1 - y_min, y_max - y1]

    u1, u2 = 0.0, 1.0

    for i in range(4):
        if p[i] == 0:
            if q[i] < 0:
                return None
        else:
            r = q[i] / p[i]

            if p[i] < 0:
                u1 = max(u1, r)
            else:
                u2 = min(u2, r)

        if u1 > u2:
            return None

    x1_clip = x1 + u1 * dx
    y1_clip = y1 + u1 * dy

    x2_clip = x1 + u2 * dx
    y2_clip = y1 + u2 * dy

    return (x1_clip, y1_clip, x2_clip, y2_clip)


if __name__ == "__main__":

    x_min, y_min = 50, 50
    x_max, y_max = 150, 100

    x1, y1 = 30, 70
    x2, y2 = 170, 90

    result = liang_barsky(
        x_min, y_min, x_max, y_max,
        x1, y1, x2, y2
    )

    fig, ax = plt.subplots()

    ax.set_title("Liang-Barsky Line Clipping Algorithm")
    ax.set_xlim(0, 200)
    ax.set_ylim(0, 150)

    rect = plt.Rectangle(
        (x_min, y_min),
        x_max - x_min,
        y_max - y_min,
        edgecolor='black',
        facecolor='none',
        lw=2
    )

    ax.add_patch(rect)

    plt.plot([x1, x2], [y1, y2], 'r--', label="Original Line")

    if result:
        x1_clip, y1_clip, x2_clip, y2_clip = result

        plt.plot(
            [x1_clip, x2_clip],
            [y1_clip, y2_clip],
            'g-', lw=2,
            label="Clipped Line"
        )
    else:
        plt.text(80, 120, "Line outside window", color='red')

    plt.legend()
    plt.grid(True)
    plt.show()
