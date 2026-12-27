"""NEON MAZE — an original, dependency-free arcade maze game.

Run with: python neon_maze.py
Controls: arrows or WASD; Space pauses; R restarts; Esc quits.
"""

import random
import tkinter as tk

TILE = 28
COLS, ROWS = 21, 17
WIDTH, HEIGHT = COLS * TILE, ROWS * TILE
TICK_MS = 105

# 21 x 17. # = wall, . = pellet, o = power orb, space = empty.
LEVEL = [
    "#####################",
    "#o....#.......#....o#",
    "#.##..#.###.#.#..##.#",
    "#.....#...#.#.#.....#",
    "###.#.###.#.#.###.#.#",
    "#...#.....#.....#...#",
    "#.#####.#...#.#####.#",
    "#.......#   #.......#",
    "#.###.# #   # #.###.#",
    "#...#.#       #.#...#",
    "#.#.#.#######.#.#.#.#",
    "#.#.............#.#.#",
    "#.###.###.#.###.###.#",
    "#.....#...#...#.....#",
    "#.###.#.#####.#.###.#",
    "#o....#.......#....o#",
    "#####################",
]

DIRECTIONS = {
    "Left": (-1, 0), "Right": (1, 0), "Up": (0, -1), "Down": (0, 1),
}
KEYS = {"a": "Left", "d": "Right", "w": "Up", "s": "Down",
        "left": "Left", "right": "Right", "up": "Up", "down": "Down"}
GHOST_COLORS = ["#ff5577", "#58dcff", "#ff9b50"]


class NeonMaze:
    def __init__(self, root):
        self.root = root
        root.title("NEON MAZE — a tiny arcade adventure")
        root.configure(bg="#080b1b")
        root.resizable(False, False)
        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT + 76,
                                bg="#080b1b", highlightthickness=0)
        self.canvas.pack(padx=14, pady=14)
        root.bind("<KeyPress>", self.keypress)
        self.reset()

    def reset(self):
        self.grid = [list(row) for row in LEVEL]
        self.player = [1, 1]
        self.direction = (0, 0)
        self.wanted = (0, 0)
        self.ghosts = [
            {"pos": [10, 7], "color": GHOST_COLORS[0], "home": [10, 7]},
            {"pos": [9, 9], "color": GHOST_COLORS[1], "home": [9, 9]},
            {"pos": [11, 9], "color": GHOST_COLORS[2], "home": [11, 9]},
        ]
        self.score = 0
        self.lives = 3
        self.power = 0
        self.paused = False
        self.ended = False
        self.frame = 0
        self.draw()
        self.root.after(TICK_MS, self.tick)

    def walkable(self, x, y):
        return 0 <= x < COLS and 0 <= y < ROWS and self.grid[y][x] != "#"

    def keypress(self, event):
        key = event.keysym.lower()
        if key == "escape":
            self.root.destroy()
        elif key == "r":
            self.reset()
        elif key == "space" and not self.ended:
            self.paused = not self.paused
            self.draw()
        elif key in KEYS and not self.ended:
            self.wanted = DIRECTIONS[KEYS[key]]

    def move_player(self):
        x, y = self.player
        wx, wy = self.wanted
        if self.walkable(x + wx, y + wy):
            self.direction = self.wanted
        dx, dy = self.direction
        if self.walkable(x + dx, y + dy):
            self.player = [x + dx, y + dy]
        x, y = self.player
        item = self.grid[y][x]
        if item == ".":
            self.score += 10
            self.grid[y][x] = " "
        elif item == "o":
            self.score += 50
            self.power = 42
            self.grid[y][x] = " "

    def move_ghost(self, ghost):
        gx, gy = ghost["pos"]
        options = [(gx + dx, gy + dy) for dx, dy in DIRECTIONS.values()
                   if self.walkable(gx + dx, gy + dy)]
        # A little wandering keeps the chase playful and unpredictable.
        px, py = self.player
        if self.power:
            options.sort(key=lambda p: abs(p[0] - px) + abs(p[1] - py), reverse=True)
        else:
            options.sort(key=lambda p: abs(p[0] - px) + abs(p[1] - py))
        if options:
            best_distance = abs(options[0][0] - px) + abs(options[0][1] - py)
            near = [p for p in options if abs(p[0] - px) + abs(p[1] - py) == best_distance]
            # Prefer the chase direction, with occasional alternate routes.
            target = options[0] if random.random() < 0.72 else random.choice(near)
            ghost["pos"] = list(target)

    def tick(self):
        if not self.paused and not self.ended:
            self.frame += 1
            self.move_player()
            if self.frame % 2 == 0:
                for ghost in self.ghosts:
                    self.move_ghost(ghost)
            if self.power:
                self.power -= 1
            self.collisions()
            if not any("." in row or "o" in row for row in self.grid):
                self.ended = True
                self.message = "MAZE CLEARED!  ✦"
            self.draw()
        self.root.after(TICK_MS, self.tick)

    def collisions(self):
        for ghost in self.ghosts:
            if ghost["pos"] == self.player:
                if self.power:
                    self.score += 200
                    ghost["pos"] = ghost["home"][:]
                else:
                    self.lives -= 1
                    if self.lives <= 0:
                        self.ended = True
                        self.message = "GAME OVER"
                    else:
                        self.player = [1, 1]
                        self.direction = (0, 0)
                        self.wanted = (0, 0)
                        for g in self.ghosts:
                            g["pos"] = g["home"][:]
                    break

    def draw(self):
        c = self.canvas
        c.delete("all")
        c.create_rectangle(0, 0, WIDTH, HEIGHT, fill="#080b1b", outline="")
        # Maze walls and glowing pellet field.
        for y, row in enumerate(self.grid):
            for x, cell in enumerate(row):
                cx, cy = x * TILE, y * TILE
                if cell == "#":
                    c.create_rectangle(cx + 2, cy + 2, cx + TILE - 2, cy + TILE - 2,
                                       fill="#142657", outline="#2545a0", width=1)
                    c.create_line(cx + 6, cy + 5, cx + TILE - 6, cy + 5,
                                  fill="#3159b5", width=1)
                elif cell == ".":
                    c.create_oval(cx + 12, cy + 12, cx + 16, cy + 16,
                                  fill="#b7d9ff", outline="")
                elif cell == "o":
                    pulse = 2 if self.frame % 4 < 2 else 0
                    c.create_oval(cx + 8 - pulse, cy + 8 - pulse,
                                  cx + 20 + pulse, cy + 20 + pulse,
                                  fill="#9efcff", outline="#ffffff", width=1)
        # Player with a directional mouth.
        px, py = self.player
        cx, cy = px * TILE + TILE / 2, py * TILE + TILE / 2
        dx, dy = self.direction
        start = {(-1, 0): 150, (1, 0): 30, (0, -1): 240, (0, 1): 120}.get((dx, dy), 30)
        mouth = 18 + (12 if self.frame % 2 else 0)
        c.create_arc(cx - 11, cy - 11, cx + 11, cy + 11, start=start + mouth / 2,
                     extent=360 - mouth, fill="#ffe34e", outline="#ffe34e", style=tk.PIESLICE)
        for ghost in self.ghosts:
            gx, gy = ghost["pos"]
            x, y = gx * TILE + 5, gy * TILE + 5
            color = "#b3a5ff" if self.power else ghost["color"]
            c.create_oval(x, y, x + 18, y + 18, fill=color, outline="")
            c.create_rectangle(x, y + 9, x + 18, y + 19, fill=color, outline="")
            c.create_oval(x + 4, y + 7, x + 8, y + 12, fill="white", outline="")
            c.create_oval(x + 11, y + 7, x + 15, y + 12, fill="white", outline="")
            c.create_oval(x + 5, y + 9, x + 7, y + 11, fill="#18234b", outline="")
            c.create_oval(x + 12, y + 9, x + 14, y + 11, fill="#18234b", outline="")
        # HUD strip.
        hy = HEIGHT + 10
        c.create_text(4, hy, anchor="nw", text=f"SCORE  {self.score:05d}",
                      fill="#d5e5ff", font=("Consolas", 13, "bold"))
        c.create_text(WIDTH - 4, hy, anchor="ne", text=f"LIVES  {'♥ ' * self.lives}",
                      fill="#ff6689", font=("Consolas", 13, "bold"))
        c.create_text(WIDTH / 2, hy + 29, text="ARROWS / WASD  •  SPACE PAUSE  •  R RESTART  •  ESC QUIT",
                      fill="#8194c1", font=("Consolas", 9))
        if self.paused or self.ended:
            label = "PAUSED" if self.paused else getattr(self, "message", "GAME OVER")
            c.create_rectangle(0, HEIGHT / 2 - 32, WIDTH, HEIGHT / 2 + 32,
                               fill="#080b1b", outline="#2545a0", width=2)
            c.create_text(WIDTH / 2, HEIGHT / 2 - 5, text=label,
                          fill="#ffe34e", font=("Consolas", 21, "bold"))
            if self.ended:
                c.create_text(WIDTH / 2, HEIGHT / 2 + 18, text="PRESS R TO PLAY AGAIN",
                              fill="#d5e5ff", font=("Consolas", 9))


def main():
    root = tk.Tk()
    NeonMaze(root)
    root.mainloop()


if __name__ == "__main__":
    main()
# CS50PythonFinalProject
