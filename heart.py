
import turtle
import math
import random


screen = turtle.Screen()
screen.title("Heart")
screen.bgcolor("black")
screen.setup(width=900, height=650)
screen.tracer(0)

t = turtle.Turtle()
t.speed(0)
t.hideturtle()
t.pensize(1)


colors = [
    "red", "blue", "lime", "yellow",
    "cyan", "magenta", "orange", "pink",
    "purple", "white"
]

total = 180


for i in range(total):

    t.penup()
    t.goto(0, 40)

    
    angle = i * (math.pi * 2) / total

   
    x = 16 * (math.sin(angle) ** 3) * 15

    y = (
        13 * math.cos(angle)
        - 5 * math.cos(2 * angle)
        - 2 * math.cos(3 * angle)
        - math.cos(4 * angle)
    ) * 15

    
    color = random.choice(colors)
    t.color(color)

   
    t.pendown()
    t.goto(x, y)

    
    for j in range(8):
        t.forward(6)
        t.backward(6)
        t.right(45)

    screen.update()


turtle.done()
