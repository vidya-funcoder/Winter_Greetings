"""Animated Christmas greeting card using Python turtle graphics.

Run:  python christmas_card.py      (close the window to exit)
"""
import math
import random
import turtle

NAME = "Vidya"   # <-- type your name here (letters A-Z and spaces)

WIDTH, HEIGHT = 900, 700
FRAME_MS = 90
BULB_COLORS = ["#ff3b3b", "#ffd93b", "#3bff6f", "#3bc8ff", "#ff6bf0", "#ff9a2e"]
SKY = "#0b1033"

# Each letter is a list of strokes on a grid 4 units wide and 6 units tall.
FONT = {
    "M": [[(0, 0), (0, 6), (2, 3), (4, 6), (4, 0)]],
    "E": [[(4, 6), (0, 6), (0, 0), (4, 0)], [(0, 3), (3, 3)]],
    "R": [[(0, 0), (0, 6), (3, 6), (4, 5), (4, 4), (3, 3), (0, 3)], [(2, 3), (4, 0)]],
    "Y": [[(0, 6), (2, 3), (4, 6)], [(2, 3), (2, 0)]],
    "C": [[(4, 5), (3, 6), (1, 6), (0, 5), (0, 1), (1, 0), (3, 0), (4, 1)]],
    "H": [[(0, 0), (0, 6)], [(4, 0), (4, 6)], [(0, 3), (4, 3)]],
    "I": [[(1, 6), (3, 6)], [(2, 6), (2, 0)], [(1, 0), (3, 0)]],
    "S": [[(4, 5), (3, 6), (1, 6), (0, 5), (0, 4), (1, 3), (3, 3),
           (4, 2), (4, 1), (3, 0), (1, 0), (0, 1)]],
    "T": [[(0, 6), (4, 6)], [(2, 6), (2, 0)]],
    "A": [[(0, 0), (2, 6), (4, 0)], [(1, 3), (3, 3)]],
    "B": [[(0, 0), (0, 6), (3, 6), (4, 5), (4, 4), (3, 3), (0, 3)],
          [(3, 3), (4, 2), (4, 1), (3, 0), (0, 0)]],
    "D": [[(0, 0), (0, 6), (2, 6), (4, 4), (4, 2), (2, 0), (0, 0)]],
    "F": [[(4, 6), (0, 6), (0, 0)], [(0, 3), (3, 3)]],
    "G": [[(4, 5), (3, 6), (1, 6), (0, 5), (0, 1), (1, 0), (3, 0), (4, 1), (4, 3), (2, 3)]],
    "J": [[(1, 6), (4, 6)], [(3, 6), (3, 1), (2, 0), (1, 0), (0, 1)]],
    "K": [[(0, 0), (0, 6)], [(4, 6), (0, 2)], [(1, 3), (4, 0)]],
    "L": [[(0, 6), (0, 0), (4, 0)]],
    "N": [[(0, 0), (0, 6), (4, 0), (4, 6)]],
    "O": [[(1, 0), (0, 1), (0, 5), (1, 6), (3, 6), (4, 5), (4, 1), (3, 0), (1, 0)]],
    "P": [[(0, 0), (0, 6), (3, 6), (4, 5), (4, 4), (3, 3), (0, 3)]],
    "Q": [[(1, 0), (0, 1), (0, 5), (1, 6), (3, 6), (4, 5), (4, 1), (3, 0), (1, 0)],
          [(2, 2), (4, 0)]],
    "U": [[(0, 6), (0, 1), (1, 0), (3, 0), (4, 1), (4, 6)]],
    "V": [[(0, 6), (2, 0), (4, 6)]],
    "W": [[(0, 6), (1, 0), (2, 3), (3, 0), (4, 6)]],
    "X": [[(0, 0), (4, 6)], [(0, 6), (4, 0)]],
    "Z": [[(0, 6), (4, 6), (0, 0), (4, 0)]],
    " ": [],
}


def make_pen():
    pen = turtle.Turtle(visible=False)
    pen.penup()
    pen.speed(0)
    return pen


def dot(pen, x, y, size, color):
    pen.goto(x, y)
    pen.dot(size, color)


def polygon(pen, points, color):
    pen.goto(points[0])
    pen.color(color)
    pen.begin_fill()
    for point in points[1:]:
        pen.goto(point)
    pen.goto(points[0])
    pen.end_fill()


def blend(color_a, color_b, t):
    """Mix two hex colours; t=0 gives color_a, t=1 gives color_b."""
    a = [int(color_a[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(color_b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(a, b))


def word_bulbs(word, center_x, base_y, unit, spacing):
    """Return evenly spaced bulb positions that trace out a word."""
    letter_w, gap = 4 * unit, 1.6 * unit
    x0 = center_x - (len(word) * letter_w + (len(word) - 1) * gap) / 2
    bulbs = []
    for i, letter in enumerate(word):
        ox = x0 + i * (letter_w + gap)
        for stroke in FONT[letter]:
            for (ax, ay), (bx, by) in zip(stroke, stroke[1:]):
                x1, y1 = ox + ax * unit, base_y + ay * unit
                x2, y2 = ox + bx * unit, base_y + by * unit
                steps = max(1, round(math.hypot(x2 - x1, y2 - y1) / spacing))
                for s in range(steps + 1):
                    p = (x1 + (x2 - x1) * s / steps, y1 + (y2 - y1) * s / steps)
                    # Skip bulbs that would overlap one already placed.
                    if all(math.dist(p, q) > spacing * 0.6 for q in bulbs):
                        bulbs.append(p)
    return bulbs


# ---------- static scenery (drawn once) ----------
def draw_background(pen):
    for _ in range(130):  # distant stars
        dot(pen, random.uniform(-440, 440), random.uniform(-100, 340),
            random.choice([2, 2, 3]), random.choice(["#ffffff", "#aab4e8"]))

    dot(pen, 385, 300, 56, "#fdf3c4")   # crescent moon
    dot(pen, 370, 310, 50, SKY)

    # snowy ground
    hill = [(x, -235 + 22 * math.sin(x / 110)) for x in range(-460, 461, 20)]
    polygon(pen, hill + [(460, -360), (-460, -360)], "#eef4ff")


def draw_tree(pen):
    polygon(pen, [(-22, -270), (22, -270), (22, -225), (-22, -225)], "#6b3e1f")
    for half_w, base, top, color in [(150, -235, -110, "#0f5f30"),
                                     (118, -165, -50, "#137a3c"),
                                     (85, -95, 10, "#18944a")]:
        polygon(pen, [(-half_w, base), (half_w, base), (0, top)], color)


def draw_gift(pen, x, y, w, h, box, ribbon):
    polygon(pen, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], box)
    mid = x + w / 2
    polygon(pen, [(mid - 5, y), (mid + 5, y), (mid + 5, y + h), (mid - 5, y + h)], ribbon)
    polygon(pen, [(mid, y + h), (mid - 18, y + h + 16), (mid - 20, y + h + 2)], ribbon)
    polygon(pen, [(mid, y + h), (mid + 18, y + h + 16), (mid + 20, y + h + 2)], ribbon)


def draw_snowman(pen, x, y):
    for dy, size in [(0, 90), (62, 66), (110, 48)]:
        dot(pen, x, y + dy, size, "#ffffff")
    for ex in (-9, 9):
        dot(pen, x + ex, y + 117, 6, "#222222")
    polygon(pen, [(x, y + 110), (x + 30, y + 104), (x, y + 102)], "#ff8c1a")
    for dy in (48, 66):
        dot(pen, x, y + dy, 7, "#222222")
    polygon(pen, [(x - 28, y + 130), (x + 28, y + 130), (x + 28, y + 137), (x - 28, y + 137)], "#c0182b")
    polygon(pen, [(x - 18, y + 137), (x + 18, y + 137), (x + 18, y + 166), (x - 18, y + 166)], "#c0182b")


# ---------- animation ----------
class Card:
    def __init__(self, screen):
        self.screen = screen
        self.lights = make_pen()
        self.snow = make_pen()
        self.frame = 0
        self.bulbs = (word_bulbs("MERRY", 0, 220, 15, 15)
                      + word_bulbs("CHRISTMAS", 0, 118, 13, 14))

        # "FROM <name>" beside the tree; long names shrink to fit.
        name = "".join(ch for ch in NAME.upper() if ch in FONT).strip()
        unit = min(6, 270 / (5.6 * (max(len("FROM"), len(name)))) - 1.6)
        self.name_bulbs = word_bulbs("FROM", 285, -110, unit, unit * 1.15)+word_bulbs(name, 285, -175, unit, unit * 1.15)
        self.name_size = 0.55 * unit / 6 + 0.05

        self.phases = [random.uniform(0, math.tau)
                       for _ in self.bulbs + self.name_bulbs]
        self.tree_lights = [(-105, -218), (-55, -205), (0, -215), (58, -200), (108, -220),
                            (-70, -148), (-20, -135), (32, -150), (75, -142),
                            (-42, -78), (8, -65), (45, -80), (-12, -30), (15, -35)]
        self.flakes = [[random.uniform(-450, 450), random.uniform(-350, 350),
                        random.uniform(2, 6)] for _ in range(90)]

    def draw_bulb(self, x, y, color, glow, size=1.0):
        """glow runs from 0 (dim) to 1 (fully lit)."""
        pen = self.lights
        if glow > 0.55:  # halo only on brightly lit bulbs
            dot(pen, x, y, 17 * size, blend(SKY, color, 0.30))
        dot(pen, x, y, 11 * size, blend(SKY, color, 0.35 + 0.65 * glow))
        if glow > 0.75:  # white-hot centre
            dot(pen, x, y, 4 * size, "#ffffff")

    def draw_lights(self):
        self.lights.clear()
        for i, (x, y) in enumerate(self.bulbs):
            # A wave of colour sweeps across the words while each bulb shimmers.
            color = BULB_COLORS[int((x + 500) / 90 + self.frame / 8) % len(BULB_COLORS)]
            glow = 0.7 + 0.3 * math.sin(self.frame * 0.45 + self.phases[i])
            self.draw_bulb(x, y, color, glow)

        for i, (x, y) in enumerate(self.name_bulbs):
            glow = 0.7 + 0.3 * math.sin(self.frame * 0.45 + self.phases[len(self.bulbs) + i])
            self.draw_bulb(x, y, "#f83bff", glow, self.name_size) 

        for i, (x, y) in enumerate(self.tree_lights):
            color = BULB_COLORS[(i + self.frame // 4) % len(BULB_COLORS)]
            dot(self.lights, x, y, 13, color)

        pulse = 1 + 0.12 * math.sin(self.frame * 0.3)  # tree-top star
        points = []
        for k in range(10):
            r = (30 if k % 2 == 0 else 12) * pulse
            a = math.pi / 2 + k * math.pi / 5
            points.append((r * math.cos(a), 18 + r * math.sin(a)))
        polygon(self.lights, points, "#ffe14d")

    def draw_snow(self):
        self.snow.clear()
        for flake in self.flakes:
            flake[1] -= flake[2] * 0.9
            flake[0] += math.sin((self.frame + flake[2] * 10) / 12)
            if flake[1] < -350:
                flake[0], flake[1] = random.uniform(-450, 450), 355
            dot(self.snow, flake[0], flake[1], flake[2], "#ffffff")

    def animate(self):
        try:
            self.draw_lights()
            self.draw_snow()
            self.screen.update()
            self.frame += 1
            self.screen.ontimer(self.animate, FRAME_MS)
        except turtle.Terminator:
            pass  # window was closed


def main():
    screen = turtle.Screen()
    screen.setup(WIDTH, HEIGHT)
    screen.title("Merry Christmas!")
    screen.bgcolor(SKY)
    screen.tracer(0)  # draw off-screen, then show whole frames (no flicker)

    scenery = make_pen()
    draw_background(scenery)
    draw_tree(scenery)
    draw_snowman(scenery, -310, -240)
    draw_gift(scenery, 170, -290, 70, 55, "#d62839", "#ffd93b")
    draw_gift(scenery, 252, -285, 50, 42, "#2e6fdb", "#9E1049")
    draw_gift(scenery, 312, -292, 62, 68, "#7b2cbf", "#3bff6f")

    message = make_pen()
    message.goto(0, -335)
    message.color("#b09510")
    message.write("Wishing you a prosperous and joyful New Year!",
                  align="center", font=("Georgia", 20, "bold italic"))

    Card(screen).animate()
    screen.mainloop()


if __name__ == "__main__":
    main()