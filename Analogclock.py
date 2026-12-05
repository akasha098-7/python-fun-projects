import turtle
import time
import math


wn = turtle.Screen()
wn.title("Analog Clock")
wn.bgcolor("black")
wn.setup(width=500, height=500)
wn.tracer(0)

face = turtle.Turtle()
face.hideturtle()
face.speed(0)
face.color("white")


clock = turtle.Turtle()
clock.hideturtle()
clock.speed(0)


def draw_face():

    
    face.penup()
    face.goto(0, -200)
    face.setheading(0)
    face.pendown()
    face.pensize(3)
    face.circle(200)

    
    for i in range(60):

        face.penup()
        face.goto(0, 0)
        face.setheading(90 - i * 6)
        face.forward(190)
        face.pendown()

        if i % 5 == 0:
            face.pensize(3)
            face.backward(12)
        else:
            face.pensize(1)
            face.backward(6)

    
    for number in range(1, 13):

        angle = number * 30

        x = 155 * math.sin(math.radians(angle))
        y = 155 * math.cos(math.radians(angle))

        face.penup()
        face.goto(x, y - 10)
        face.write(
            str(number),
            align="center",
            font=("Arial", 14, "normal")
        )



def draw_hand(angle, length, color, width):

    clock.penup()
    clock.goto(0, 0)
    clock.setheading(90 - angle)
    clock.color(color)
    clock.pensize(width)
    clock.pendown()
    clock.forward(length)
    clock.penup()



def draw_clock():

    clock.clear()

    now = time.localtime()

    sec = now.tm_sec
    minute = now.tm_min
    hour = now.tm_hour % 12

    
    sec_angle = sec * 6
    min_angle = minute * 6 + sec * 0.1
    hour_angle = hour * 30 + minute * 0.5

    
    draw_hand(sec_angle, 150, "red", 1)
    draw_hand(min_angle, 120, "green", 3)
    draw_hand(hour_angle, 80, "blue", 5)

   
    clock.goto(0, 0)
    clock.dot(8, "white")

    wn.update()

    
    wn.ontimer(draw_clock, 1000)



draw_face()
draw_clock()

wn.mainloop()