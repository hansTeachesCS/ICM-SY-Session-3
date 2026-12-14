# Jigsaw · Group B
# Key Presses: brush size and clear
# Sample for Group B, tested in Pickcode. + (or =) thickens the brush, - thins it, c clears the canvas. brushWeight changes inside keyPressed(), so it needs global. = is included because + needs Shift.

from processing import *

brushWeight = 6

def setup():
    size(600, 400)
    background(245)

def draw():
    if mousePressed:
        stroke(11, 34, 101)
        strokeWeight(brushWeight)
        line(pmouseX, pmouseY, mouseX, mouseY)

def keyPressed():
    global brushWeight
    if key == '+' or key == '=':
        brushWeight = brushWeight + 2
    elif key == '-':
        brushWeight = max(1, brushWeight - 2)
    elif key == 'c':
        background(245)

draw = draw
keyPressed = keyPressed
run()
