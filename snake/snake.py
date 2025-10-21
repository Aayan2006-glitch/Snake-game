import turtle
import time
import random

delay = 0.0813
score = 0
high_score = 0
started = False

# Screen setup
wn = turtle.Screen()
wn.title("🐍 Snake Game")
wn.bgcolor("#1a1a1a")  # dark gray background
wn.setup(width=600, height=650)  # extra space for scoreboard
wn.tracer(0)

# Draw border
border = turtle.Turtle()
border.speed(0)
border.color("white")
border.pensize(3)
border.penup()
border.goto(-300, -300)
border.pendown()
for _ in range(4):
    border.forward(600)
    border.left(90)
border.hideturtle()

# Scoreboard background box
score_box = turtle.Turtle()
score_box.speed(0)
score_box.color("white")
score_box.penup()
score_box.hideturtle()
score_box.goto(-300, 300)  
score_box.pendown()
score_box.begin_fill()
score_box.fillcolor("#333333")  # dark gray box
for _ in range(2):
    score_box.forward(600)
    score_box.right(90)
    score_box.forward(50)
    score_box.right(90)
score_box.end_fill()

# Snake head
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("lime")
head.penup()
head.goto(0,0)
head.direction = "stop"

# Snake food
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()
food.goto(0,100)

segments = []

# Pen for score
pen = turtle.Turtle()
pen.speed(0)
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)  # position above border
pen.write("Score: 0    High Score: 0", align="center", font=("Verdana", 18, "bold"))

# Start message
start_msg = turtle.Turtle()
start_msg.speed(0)
start_msg.color("yellow")
start_msg.penup()
start_msg.hideturtle()
start_msg.goto(0, 40)
start_msg.write("Press W A S D to move", align="center", font=("Verdana", 22, "bold"))

# Functions
def start_game():
    global started
    if not started:
        started = True
        start_msg.clear()

def go_up():
    if head.direction != "down":
        head.direction = "up"
        start_game()

def go_down():
    if head.direction != "up":
        head.direction = "down"
        start_game()

def go_left():
    if head.direction != "right":
        head.direction = "left"
        start_game()

def go_right():
    if head.direction != "left":
        head.direction = "right"
        start_game()

def move():
    if head.direction == "up":
        head.sety(head.ycor() + 20)
    if head.direction == "down":
        head.sety(head.ycor() - 20)
    if head.direction == "left":
        head.setx(head.xcor() - 20)
    if head.direction == "right":
        head.setx(head.xcor() + 20)

# Keyboard bindings
wn.listen()
wn.onkeypress(go_up, "w")
wn.onkeypress(go_down, "s")
wn.onkeypress(go_left, "a")
wn.onkeypress(go_right, "d")

def game_loop():
    global delay, score, high_score

    wn.update()

    if not started:
        wn.ontimer(game_loop, 50)
        return

    # border collision
    if head.xcor() > 290 or head.xcor() < -290 or head.ycor() > 220 or head.ycor() < -290:
        time.sleep(1)
        head.goto(0,0)
        head.direction = "stop"
        for seg in segments:
            seg.goto(1000,1000)
        segments.clear()
        score = 0
        delay = 0.1
        pen.clear()
        pen.write(f"Score: {score}    High Score: {high_score}", align="center", font=("Verdana", 18, "bold"))

    # food collision
    if head.distance(food) < 20:
        FOOD_PADDING = 20
        x = random.randint(-280 + FOOD_PADDING, 280 - FOOD_PADDING)
        y = random.randint(-265 + FOOD_PADDING, 220 - FOOD_PADDING)
        food.goto(x, y)

        new_seg = turtle.Turtle()
        new_seg.speed(0)
        new_seg.shape("square")
        new_seg.color("lime green" if len(segments) % 2 == 0 else "dark green")
        new_seg.penup()
        segments.append(new_seg)

        delay = max(0.05, delay - 0.001)
        score += 10
        if score > high_score:
            high_score = score
        pen.clear()
        pen.write(f"Score: {score}    High Score: {high_score}", align="center", font=("Verdana", 18, "bold"))

    # move segments
    for i in range(len(segments)-1, 0, -1):
        x = segments[i-1].xcor()
        y = segments[i-1].ycor()
        segments[i].goto(x, y)

    if len(segments) > 0:
        segments[0].goto(head.xcor(), head.ycor())

    move()

    # self collision
    for seg in segments:
        if seg.distance(head) < 20:
            time.sleep(1)
            head.goto(0,0)
            head.direction = "stop"
            for seg in segments:
                seg.goto(1000,1000)
            segments.clear()
            score = 0
            delay = 0.1
            pen.clear()
            pen.write(f"Score: {score}    High Score: {high_score}", align="center", font=("Verdana", 18, "bold"))

    wn.ontimer(game_loop, int(delay * 1000))  # schedule next frame

# Start game loop
game_loop()
wn.mainloop()
