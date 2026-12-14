# Warm-up stretch · Medium
# One Shape Responds: mouse over the shape
# The rectangle changes only when the mouse is inside it. Four conditions joined with and. This is the collision check from the 10:50 demo, written out longhand.

from processing import *

def setup():
    size(600, 400)

def draw():
    background(220)
    if mouseX > 60 and mouseX < 290 and mouseY > 150 and mouseY < 350:
        fill(245, 166, 35)
    else:
        fill(255)
    rect(60, 150, 230, 200)

draw = draw
run()
