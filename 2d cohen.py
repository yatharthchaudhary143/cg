import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 1000, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Cohen-Sutherland Clipping + Window-Viewport Mapping")

clock = pygame.time.Clock()

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (50, 120, 255)
RED = (220, 50, 50)
GREEN = (50, 200, 80)
GRAY = (200, 200, 200)

WORLD_AREA = pygame.Rect(0, 0, WIDTH // 2, HEIGHT)
VIEWPORT_AREA = pygame.Rect(WIDTH // 2, 0, WIDTH // 2, HEIGHT)

WIN_XMIN, WIN_YMIN = 120, 120
WIN_XMAX, WIN_YMAX = 420, 420

VP_XMIN, VP_YMIN = VIEWPORT_AREA.left + 80, 100
VP_XMAX, VP_YMAX = VIEWPORT_AREA.left + (VIEWPORT_AREA.width - 80), 420

LINES = [
    (20, 50, 520, 470),
    (150, 150, 350, 350),
    (10, 300, 100, 300),
    (300, 500, 300, 50),
    (200, 50, 200, 460),
    (500, 200, 600, 300),
]

INSIDE = 0
LEFT = 1
RIGHT = 2
BOTTOM = 4
TOP = 8


def compute_outcode(x, y, xmin, ymin, xmax, ymax):
    code = INSIDE

    if x < xmin:
        code |= LEFT
    elif x > xmax:
        code |= RIGHT

    if y < ymin:
        code |= TOP
    elif y > ymax:
        code |= BOTTOM

    return code


def cohen_sutherland_clip(x1, y1, x2, y2, xmin, ymin, xmax, ymax):
    out1 = compute_outcode(x1, y1, xmin, ymin, xmax, ymax)
    out2 = compute_outcode(x2, y2, xmin, ymin, xmax, ymax)

    accept = False

    while True:
        if (out1 | out2) == 0:
            accept = True
            break

        elif (out1 & out2) != 0:
            break

        else:
            if out1 != 0:
                outcode_out = out1
                x_out, y_out = x1, y1
            else:
                outcode_out = out2
                x_out, y_out = x2, y2

            if outcode_out & TOP:
                x_int = x_out + (x2 - x1) * (ymin - y_out) / (y2 - y1) if (y2 - y1) != 0 else x_out
                y_int = ymin

            elif outcode_out & BOTTOM:
                x_int = x_out + (x2 - x1) * (ymax - y_out) / (y2 - y1) if (y2 - y1) != 0 else x_out
                y_int = ymax

            elif outcode_out & RIGHT:
                y_int = y_out + (y2 - y1) * (xmax - x_out) / (x2 - x1) if (x2 - x1) != 0 else y_out
                x_int = xmax

            elif outcode_out & LEFT:
                y_int = y_out + (y2 - y1) * (xmin - x_out) / (x2 - x1) if (x2 - x1) != 0 else y_out
                x_int = xmin

            else:
                break

            if outcode_out == out1:
                x1, y1 = x_int, y_int
                out1 = compute_outcode(x1, y1, xmin, ymin, xmax, ymax)
            else:
                x2, y2 = x_int, y_int
                out2 = compute_outcode(x2, y2, xmin, ymin, xmax, ymax)

    if accept:
        return True, (x1, y1, x2, y2)
    else:
        return False, None


def window_to_viewport(xw, yw, wxmin, wymin, wxmax, wymax,
                       vxmin, vymin, vxmax, vymax):

    sx = (vxmax - vxmin) / (wxmax - wxmin)
    sy = (vymax - vymin) / (wymax - wymin)

    xv = vxmin + (xw - wxmin) * sx
    yv = vymin + (yw - wymin) * sy

    return xv, yv


def draw_scene():
    screen.fill(WHITE)

    pygame.draw.line(screen, GRAY, (WIDTH // 2, 0), (WIDTH // 2, HEIGHT), 2)

    pygame.draw.rect(screen, BLACK, WORLD_AREA, 1)
    pygame.draw.rect(screen, BLACK, VIEWPORT_AREA, 1)

    pygame.draw.rect(
        screen, BLACK,
        (WIN_XMIN, WIN_YMIN, WIN_XMAX - WIN_XMIN, WIN_YMAX - WIN_YMIN), 2
    )

    pygame.draw.rect(
        screen, BLACK,
        (VP_XMIN, VP_YMIN, VP_XMAX - VP_XMIN, VP_YMAX - VP_YMIN), 2
    )

    for ln in LINES:
        x1, y1, x2, y2 = ln

        pygame.draw.line(screen, BLUE, (x1, y1), (x2, y2), 2)

        accept, clipped = cohen_sutherland_clip(
            x1, y1, x2, y2,
            WIN_XMIN, WIN_YMIN, WIN_XMAX, WIN_YMAX
        )

        if accept:
            cx1, cy1, cx2, cy2 = clipped

            pygame.draw.line(screen, RED, (cx1, cy1), (cx2, cy2), 3)

            vx1, vy1 = window_to_viewport(
                cx1, cy1,
                WIN_XMIN, WIN_YMIN, WIN_XMAX, WIN_YMAX,
                VP_XMIN, VP_YMIN, VP_XMAX, VP_YMAX
            )

            vx2, vy2 = window_to_viewport(
                cx2, cy2,
                WIN_XMIN, WIN_YMIN, WIN_XMAX, WIN_YMAX,
                VP_XMIN, VP_YMIN, VP_XMAX, VP_YMAX
            )

            pygame.draw.line(screen, GREEN, (vx1, vy1), (vx2, vy2), 3)

            pygame.draw.circle(screen, RED, (int(cx1), int(cy1)), 4)
            pygame.draw.circle(screen, RED, (int(cx2), int(cy2)), 4)

            pygame.draw.circle(screen, GREEN, (int(vx1), int(vy1)), 4)
            pygame.draw.circle(screen, GREEN, (int(vx2), int(vy2)), 4)

        else:
            pygame.draw.line(screen, (170, 170, 170), (x1, y1), (x2, y2), 1)

    font = pygame.font.SysFont(None, 20)

    screen.blit(
        font.render("World (Original Lines & Clipping Window)", True, BLACK),
        (20, 10)
    )

    screen.blit(
        font.render("Viewport (Mapped Clipped Lines)", True, BLACK),
        (VIEWPORT_AREA.left + 20, 10)
    )

    screen.blit(
        font.render("Clipping Window", True, BLACK),
        (WIN_XMIN, WIN_YMIN - 20)
    )

    screen.blit(
        font.render("Viewport Window", True, BLACK),
        (VP_XMIN, VP_YMIN - 20)
    )


def main():
    running = True

    while running:
        clock.tick(30)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

        draw_scene()
        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
