# Draw with Mouse · predict and reveal
# How Does pmouseX Work? (by hand)
# The 3-minute predict-and-reveal. prevX and prevY do pmouseX's job by hand, so draw() needs global. Reveal: move the last two lines to the top of draw() and nothing draws, because the line has no length.

from processing import *

prevX = 0
prevY = 0

def setup():
    size(600, 400)
    background(245)

def draw():
    global prevX, prevY
    if mousePressed:
        stroke(11, 34, 101)
        strokeWeight(6)
        line(prevX, prevY, mouseX, mouseY)
    # remember the mouse for the next frame
    prevX = mouseX
    prevY = mouseY

draw = draw
run()
