# Draw with Mouse · 10:10
# One Frame Ago: pmouseX trailing line
# Quick demo of what pmouseX holds. background() is in draw(), so only this frame's line shows: a short tail from where the mouse was one frame ago. Move fast for a longer tail. The console prints both values.

from processing import *

def setup():
    size(600, 400)

def draw():
    background(220)
    stroke(0)
    strokeWeight(4)
    line(pmouseX, pmouseY, mouseX, mouseY)
    print(mouseX, pmouseX)

draw = draw
run()
