# Jigsaw · Group A
# Mouse Clicks: a light switch button
# Sample for Group A, in the spirit of the Light Switch Game. mousePressed() runs once per click. mouseInside() turns the switch plate into a button. lightOn changes inside a function, so it needs global.

from processing import *

lightOn = False

def mouseInside(x, y, w, h):
    return (mouseX > x and mouseX < x + w
            and mouseY > y and mouseY < y + h)

def setup():
    size(600, 400)

def draw():
    if lightOn:
        background(255, 230, 140)
    else:
        background(30, 30, 40)

    fill(235)
    rect(250, 130, 100, 150)          # switch plate
    fill(150)
    if lightOn:
        rect(285, 160, 30, 40)        # toggle up
    else:
        rect(285, 210, 30, 40)        # toggle down

def mousePressed():
    global lightOn
    if mouseInside(250, 130, 100, 150):
        lightOn = not lightOn

draw = draw
mousePressed = mousePressed
run()
