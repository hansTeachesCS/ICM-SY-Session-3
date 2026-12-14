# Collision resources
# collide2d.py: collidePointRect
# The same check using your library. collide2d.py sits in the project as a second file. collidePointRect counts the edges as inside, unlike mouseInside().

from processing import *

from collide2d import *

def setup():
    size(400, 400)

def draw():
    background(220)
    fill(255)
    rect(150, 150, 100, 100)
    if collidePointRect(mouseX, mouseY, 150, 150, 100, 100):
        background(0)
        fill(245, 166, 35)
        rect(150, 150, 100, 100)

draw = draw
run()
