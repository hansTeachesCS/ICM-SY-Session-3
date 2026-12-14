# PRIMM · Option 1: Modify
# Exactly One Light On
# Answer key for the Modify option. Yellow is added, and if/elif/else guarantees exactly one light is on wherever the mouse is. The middle zone uses and.

from processing import *

def setup():
    size(600, 400)

def draw():
    background(40)
    fill(30)
    rect(250, 40, 100, 320)

    red = 80
    yellow = 80
    green = 80
    if mouseX < 200:
        red = 255
    elif mouseX >= 200 and mouseX < 400:
        yellow = 255
    else:
        green = 255

    fill(red, 40, 40)
    ellipse(300, 110, 70, 70)
    fill(yellow, yellow, 40)
    ellipse(300, 200, 70, 70)
    fill(40, green, 40)
    ellipse(300, 290, 70, 70)

draw = draw
run()
