# Warm-up stretch · Mild
# One Shape Responds: mouse on one side
# The rectangle turns orange whenever the mouse is on the right half. One if/else around fill().

from processing import *

def setup():
    size(600, 400)

def draw():
    background(220)
    if mouseX > width / 2:
        fill(245, 166, 35)
    else:
        fill(255)
    rect(60, 150, 230, 200)

draw = draw
run()
