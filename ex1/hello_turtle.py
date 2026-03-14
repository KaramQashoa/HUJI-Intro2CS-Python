#################################################################
# FILE : hello_turtle.py
# WRITER : Karam.qashoa , karam.qashoa@bave.cs.huji.ac.il , 326608569
# EXERCISE : intro2cs semester_1
#############################################################
import turtle

def draw_triangle():
    turtle.forward(45)
    turtle.right(120)
    turtle.forward(45)
    turtle.right(120)
    turtle.forward(45)
    turtle.right(120)

def draw_sail():
    turtle.left(90)
    turtle.forward(50)
    turtle.right(150)
    draw_triangle()
    turtle.right(30)
    turtle.up()
    turtle.forward(50)
    turtle.down()
    turtle.left(90)

def draw_ship():
    turtle.forward(50)
    draw_sail()
    turtle.forward(50)
    draw_sail()
    turtle.forward(50)
    draw_sail()
    turtle.forward(50)
    turtle.right(120)
    turtle.forward(20)
    turtle.right(60)
    turtle.forward(180)
    turtle.right(60)
    turtle.forward(20)
    turtle.right(30)

def draw_fleet():
    draw_ship()
    turtle.left(90)
    turtle.up()
    turtle.right(180)
    turtle.forward(300)
    turtle.down()
    draw_ship()
    turtle.left(90)


if __name__ == "__main__" :
    draw_fleet()
    turtle.done()
