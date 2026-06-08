import pygame

pygame.init()

width, height = 400, 400
window = pygame.display.set_mode((width, height))
clock = pygame.time.Clock()
last = pygame.time.get_ticks()
rect_x, rect_y = 100, 100
rect_width, rect_height = 100, 100
rect = pygame.Rect(rect_x, rect_y, rect_width, rect_height)

x1, y1, r1, mx1, my1 = 100, 200, 10, 2, 0.5
x2, y2, r2, mx2, my2 = 200, 200, 10, 2, 0.5
x3, x4 = 100, 100

def move(c, v, r, m):
    c += v
    if c < r: c, v = r, -v
    if c > m-r: c, v = m-r, -v
    return c, v

def draw():
    pygame.draw.rect(window, (255,255,255), rect)
    pygame.draw.circle(window, (255, 0, 0), (round(x1), round(y1)), r1, 4)
    now = pygame.time.get_ticks()
    if now - last >= 300:
        pygame.draw.circle(window, (0, 0, 255), (round(x2), round(y2)), r2, 4)

hit_count = 0
run = True
while run:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    x1, mx1 = move(x1, mx1, r1, width)
    y1, my1 = move(y1, my1, r1, height)
    x2, mx2 = move(x2, mx2, r2, width)
    y2, my2 = move(y2, my2, r2, height)

    v1 = pygame.math.Vector2(x1, y1)
    v2 = pygame.math.Vector2(x2, y2)
    v3 = pygame.math.Vector2(x3, x4)
    if v1.distance_to(v2) < r1 + r2 - 2:
        hit_count += 1
        print("Collision:", hit_count)
        nv = v2 - v1
        m1 = pygame.math.Vector2(mx1, my1).reflect(nv)
        m2 = pygame.math.Vector2(mx2, my2).reflect(nv)
        mx1, my1 = m1.x, m1.y
        mx2, my2 = m2.x, m2.y
    if v1.distance_to(v3) < r1 + x3:

        print("Rect Collision")
    window.fill((127, 127, 127))
    draw()
    pygame.display.flip()