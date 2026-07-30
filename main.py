import turtle
import random

screen = turtle.Screen()
screen.title("Space Invaders Part 1")
screen.bgcolor("black")
screen.setup(width=800, height=600)

score = 0

score_pen = turtle.Turtle()
score_pen.hideturtle()
score_pen.color("white")
score_pen.penup()
score_pen.goto(-380, 260)
score_pen.write(f"Score: {score}", font=("Arial", 16, "normal"))

player = turtle.Turtle()
player.shape("triangle")
player.color("cyan")
player.penup()
player.goto(0, -250)
player.setheading(90)

enemies = []

for i in range(7):
    enemy = turtle.Turtle()
    enemy.shape("circle")
    enemy.color("red")
    enemy.penup()
    enemy.goto(random.randint(-350, 350), random.randint(-100, 250))
    enemies.append(enemy)

def move_left():
    x = player.xcor() - 20
    if x > -380:
        player.setx(x)

def move_right():
    x = player.xcor() + 20
    if x < 380:
        player.setx(x)

screen.listen()
screen.onkeypress(move_left, "Left")
screen.onkeypress(move_right, "Right")

while True:
    for enemy in enemies:
        if player.distance(enemy) < 25:
            score += 1

            score_pen.clear()
            score_pen.write(
                f"Score: {score}",
                font=("Arial", 16, "normal")
            )

            enemy.goto(
                random.randint(-350, 350),
                random.randint(-100, 250)
            )

screen.mainloop()