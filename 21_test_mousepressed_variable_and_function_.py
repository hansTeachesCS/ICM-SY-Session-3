# Reference · Pickcode behavior
# Test: mousePressed variable and function together
# The test from Sunday. In Pickcode, if mousePressed: (the variable) and def mousePressed(): (the event) work side by side. The brush paints only while held, and the console prints once per press. In plain Python one name can't be both.

from processing import *

def setup():
    size(600, 400)
    background(245)

def draw():
    # brush: paints only while the button is held
    if mousePressed:
        stroke(11, 34, 101)
        strokeWeight(6)
        line(pmouseX, pmouseY, mouseX, mouseY)

def mousePressed():
    # click event: prints once per press
    print("click at", mouseX, mouseY)

draw = draw
mousePressed = mousePressed
run()
