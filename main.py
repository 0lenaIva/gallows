from turtle import *
from random import *

colors = ["#c0392b", "#8e44ad", "#2471a3", "#138d75", "#f1c40f","#e74c3c","#5dade2"]
x_start,y_start = 250,-150
r=95
starting_angle = 360/7
word='qwerty'
count = 0

def start(x,y):
    penup()
    goto(x,y)
    pendown()

def draw_petal(col, radius):
    color(col)
    begin_fill()
    circle(radius, 60)
    lt(120)
    circle(radius, 60)
    end_fill()

def draw_stem():
    global x_start, y_start
    start(x_start, y_start)
    setheading(90)
    color('green')
    width(20)

    fd(50)
    setheading(135)
    draw_petal('green', 100)
    setheading(25)
    draw_petal('green', 65)
    setheading(90)
    fd(150)

def draw_petals():
    global starting_angle, x_start, y_start, colors,r
    width(20)
    k = starting_angle
    for i in range(7):
        start(x_start, y_start + 225)
        setheading(k)
        draw_petal(colors[i], r)
        k += starting_angle

def draw_flower():
    draw_stem()
    draw_petals()

def write_ask(word):
    start(-250, 100)
    setheading(0)
    width(4)
    color('black')
    for w in word:
        fd(30)
        penup()
        fd(15)
        pendown()

def write_right(letter):
    global word, count
    start(-250, 105)
    color('black')
    setheading(0)
    penup()
    for w in word:
        if w == letter:
            pendown()
            write(letter, font=('Arial',32))
            penup()
            count+= 1
        fd(45)
    return count

speed(0)
draw_flower()
write_ask(word)
while True:
    l = input('введіть літеру').lower()
    c = write_right(l)
    if c == len(word):break

done()
