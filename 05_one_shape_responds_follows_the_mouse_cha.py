# Warm-up stretch · Challenging
# One Shape Responds: follows the mouse, changes by quadrant
# A circle follows the mouse and looks different in each quarter of the canvas. Nested if/else: the outer check picks left or right, the inner check picks top or bottom.

from processing import *

def setup():
    size(600, 400)

def draw():
    background(220)
    if mouseX < width / 2:
        if mouseY < height / 2:
            fill(229, 72, 77)          # top left: red, small
            d = 40
        else:
            fill(48, 164, 108)         # bottom left: green, medium
            d = 70
    else:
        if mouseY < height / 2:
            fill(46, 98, 255)          # top right: blue, large
            d = 100
        else:
            fill(245, 166, 35)         # bottom right: orange, huge
            d = 130
    ellipse(mouseX, mouseY, d, d)

draw = draw
run()
