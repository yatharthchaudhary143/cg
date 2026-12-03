
import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots(figsize=(14, 6))
ax.set_aspect('equal')
ax.set_xlim(-5, 55)
ax.set_ylim(-10, 25)
ax.set_title("2D Shapes in One Line: Hut | Face | Kite | Fish", fontsize=14, fontweight='bold')
ax.axis('off')

def draw_hut(x_offset=0, y_offset=0):
    base_x = np.array([0, 0, 10, 10, 0]) + x_offset
    base_y = np.array([0, 10, 10, 0, 0]) + y_offset
    ax.fill(base_x, base_y, color='#D2691E', alpha=0.8, edgecolor='black')

    roof_x = np.array([0, 5, 10]) + x_offset
    roof_y = np.array([10, 15, 10]) + y_offset
    ax.fill(roof_x, roof_y, color='#8B4513', edgecolor='black')

    ax.fill(
        [4+x_offset, 4+x_offset, 6+x_offset, 6+x_offset],
        [0+y_offset, 5+y_offset, 5+y_offset, 0+y_offset],
        color='#654321'
    )

    ax.fill(
        [1.5+x_offset, 3.5+x_offset, 3.5+x_offset, 1.5+x_offset],
        [6+y_offset, 6+y_offset, 8+y_offset, 8+y_offset],
        color='skyblue', edgecolor='black'
    )

    ax.text(5+x_offset, -2+y_offset, "HUT", fontsize=12, color='brown', ha='center', fontweight='bold')


def draw_face(x_offset=15, y_offset=0):
    face_center = (5+x_offset, 8+y_offset)
    face = plt.Circle(face_center, 4, color='peachpuff', ec='black', lw=2)
    ax.add_patch(face)

    ax.add_patch(plt.Circle((3.5+x_offset, 9.5+y_offset), 0.4, color='black'))
    ax.add_patch(plt.Circle((6.5+x_offset, 9.5+y_offset), 0.4, color='black'))

    theta = np.linspace(0, np.pi, 100)
    ax.plot(5+x_offset + 2*np.cos(theta), 7+y_offset + 0.7*np.sin(theta), color='red', lw=2)

    ax.text(5+x_offset, -2+y_offset, "FACE", fontsize=12, color='darkred', ha='center', fontweight='bold')


def draw_kite(x_offset=30, y_offset=0):
    kite_x = np.array([0, 3, 0, -3, 0]) + x_offset
    kite_y = np.array([10, 5, 0, 5, 10]) + y_offset
    ax.fill(kite_x, kite_y, color='violet', alpha=0.8, edgecolor='purple', lw=2)

    ax.plot([x_offset, x_offset-5], [0+y_offset, -5+y_offset], color='black', linestyle='--')

    ax.text(x_offset, -2+y_offset, "KITE", fontsize=12, color='purple', ha='center', fontweight='bold')


def draw_fish(x_offset=45, y_offset=5):
    t = np.linspace(0, 2*np.pi, 200)

    x_body = x_offset + 5*np.cos(t)
    y_body = y_offset + 2*np.sin(t)
    ax.fill(x_body, y_body, color='#00BFFF', edgecolor='navy', lw=2)

    tail_x = [x_offset-5, x_offset-7, x_offset-7, x_offset-5]
    tail_y = [y_offset+1, y_offset+2.5, y_offset-2.5, y_offset-1]
    ax.fill(tail_x, tail_y, color='#1E90FF', edgecolor='navy')

    ax.fill(
        [x_offset-1, x_offset+1, x_offset+0.5],
        [y_offset+2, y_offset+3.5, y_offset+2.2],
        color='#1E90FF', edgecolor='navy'
    )

    ax.fill(
        [x_offset-1, x_offset+1, x_offset+0.5],
        [y_offset-2, y_offset-3.5, y_offset-2.2],
        color='#1E90FF', edgecolor='navy'
    )

    ax.add_patch(plt.Circle((x_offset+3, y_offset+0.5), 0.25, color='white', ec='black'))
    ax.add_patch(plt.Circle((x_offset+3, y_offset+0.5), 0.1, color='black'))

    ax.text(x_offset, y_offset-5, "FISH", fontsize=12, color='blue', ha='center', fontweight='bold')


draw_hut(0, 0)
draw_face(15, 0)
draw_kite(30, 0)
draw_fish(45, 5)

plt.show()
