import turtle
import random
import time

# --- Screen setup ---
wn = turtle.Screen()
wn.title("Pac-Man Lite (Step Movement + Slower Ghosts)")
wn.bgcolor("black")
wn.setup(width=700, height=700)
wn.tracer(0)

# --- Maze layout ---
level = [
    "XXXXXXXXXXXXXXX",
    "X.............X",
    "X.XXX.X.XXX.X.X",
    "X.X...X...X...X",
    "X.X.XXX.XXX.X.X",
    "X.............X",
    "X.XXX.X.X.XXX.X",
    "X.....P.......X",
    "X.XXX.X.X.XXX.X",
    "X.............X",
    "X.X.XXX.XXX.X.X",
    "X...X...X...X.X",
    "X.X.XXX.XXX.X.X",
    "X.....G.......X",
    "XXXXXXXXXXXXXXX"
]

# --- Pen (draw walls) ---
class Pen(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.shape("square")
        self.color("blue")
        self.penup()
        self.speed(0)

# --- Player ---
class Player(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("yellow")
        self.penup()
        self.speed(0)

    def move(self, dx, dy):
        new_x = self.xcor() + dx
        new_y = self.ycor() + dy
        if (new_x, new_y) not in walls:  # only move if no wall
            self.goto(new_x, new_y)

# --- Ghost ---
class Ghost(turtle.Turtle):
    def __init__(self, x, y):
        super().__init__()
        self.shape("circle")
        self.color("red")
        self.penup()
        self.speed(0)
        self.goto(x, y)
        self.counter = 0  # movement delay counter

    def move(self, target):
        self.counter += 1
        if self.counter < 20:  # higher = slower ghost
            return
        self.counter = 0

        options = []
        px, py = target.xcor(), target.ycor()
        gx, gy = self.xcor(), self.ycor()

        # Prefer chasing Pac-Man
        if px > gx: options.append((24, 0))
        if px < gx: options.append((-24, 0))
        if py > gy: options.append((0, 24))
        if py < gy: options.append((0, -24))

        random.shuffle(options)

        for dx, dy in options:
            new_x, new_y = gx + dx, gy + dy
            if (new_x, new_y) not in walls:
                self.goto(new_x, new_y)
                return

        # fallback random move
        dx, dy = random.choice([(24,0),(-24,0),(0,24),(0,-24)])
        if (gx+dx, gy+dy) not in walls:
            self.goto(gx+dx, gy+dy)

# --- Setup maze ---
pen = Pen()
player = Player()
ghosts = []
foods = []
walls = []

def setup_maze(level):
    for y in range(len(level)):
        for x in range(len(level[y])):
            char = level[y][x]
            screen_x = -288 + (x * 24)
            screen_y = 288 - (y * 24)

            if char == "X":
                pen.goto(screen_x, screen_y)
                pen.stamp()
                walls.append((screen_x, screen_y))

            if char == ".":
                dot = turtle.Turtle()
                dot.shape("circle")
                dot.color("white")
                dot.shapesize(0.2, 0.2)
                dot.penup()
                dot.goto(screen_x, screen_y)
                foods.append(dot)

            if char == "P":
                player.goto(screen_x, screen_y)

            if char == "G":
                ghost = Ghost(screen_x, screen_y)
                ghosts.append(ghost)

setup_maze(level)

# --- Controls ---
wn.listen()
wn.onkeypress(lambda: player.move(-24, 0), "Left")
wn.onkeypress(lambda: player.move(24, 0), "Right")
wn.onkeypress(lambda: player.move(0, 24), "Up")
wn.onkeypress(lambda: player.move(0, -24), "Down")

# --- Game loop ---
while True:
    wn.update()

    # Eat food
    for food in foods[:]:
        if player.distance(food) < 10:
            food.hideturtle()
            foods.remove(food)

    # Move ghosts slowly
    for ghost in ghosts:
        ghost.move(player)
        if player.distance(ghost) < 20:
            player.write(" GAME OVER ", align="center", font=("Arial", 24, "bold"))
            time.sleep(2)
            wn.bye()
            quit()

    # Win condition
    if not foods:
        player.write(" YOU WIN! ", align="center", font=("Arial", 24, "bold"))
        time.sleep(2)
        wn.bye()
        quit()
