# Collisions demo · 10:50
# Is the Mouse Inside?
# The live-coded collisions demo. mouseInside() is four conditions joined with and, wrapped in a function so every button reuses it. Edges don't count: on exactly x = 100 the check is False.

from processing import *

def mouseInside(x, y, w, h):
    return (mouseX > x and mouseX < x + w
            and mouseY > y and mouseY < y + h)

def setup():
    size(600, 400)

def draw():
    background(245)
    if mouseInside(100, 100, 120, 80):
        fill(245, 166, 35)
    else:
        fill(200)
    rect(100, 100, 120, 80)

draw = draw
run()
