# Loops path · Make
# Loop Your Palette in the Drawing App
# The swatch strip drawn with one for loop, each color built from i. Clicking works out which swatch from the mouse: (mouseX - 20) // 60. Stretch answer included: a second row.

from processing import *

pick = 0

def setup():
    size(600, 400)
    background(245)

def drawSwatches():
    noStroke()
    fill(60, 60, 70)
    rect(0, 0, 600, 70)
    for i in range(8):
        fill(i * 30, 100, 200)
        rect(20 + i * 60, 10, 50, 50)

def draw():
    drawSwatches()
    if mousePressed and mouseY > 70:
        stroke(pick * 30, 100, 200)
        strokeWeight(6)
        line(pmouseX, pmouseY, mouseX, mouseY)

def mousePressed():
    global pick
    if mouseY > 10 and mouseY < 60 and mouseX > 20 and mouseX < 500:
        pick = (mouseX - 20) // 60

draw = draw
mousePressed = mousePressed
run()

# Stretch: a second row (put inside drawSwatches)
#   for i in range(8):
#       fill(200, i * 30, 100)
#       rect(20 + i * 60, 70, 50, 50)
