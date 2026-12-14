# map() reveal · optional
# map() for brush size
# The optional extension on the map() slide. Moving the mouse down makes the brush thicker: map() turns 0 to height into a stroke weight of 1 to 20.

from processing import *

def setup():
    size(600, 400)
    background(245)

def draw():
    if mousePressed:
        w = map(mouseY, 0, height, 1, 20)
        stroke(11, 34, 101)
        strokeWeight(w)
        line(pmouseX, pmouseY, mouseX, mouseY)

draw = draw
run()
