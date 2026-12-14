# Draw with Mouse · Add a Brush
# Add a Brush: hover swatches
# Answer key for Add a Brush. Swatches live in drawSwatches(), called at the top of draw() so they never get painted over. Hovering a swatch picks its color. Notice the problem: crossing the strip changes color by accident. Clicks fix that after the jigsaw.

from processing import *

brushR = 11
brushG = 34
brushB = 101
brushWeight = 6

def setup():
    size(600, 400)
    background(245)

def drawSwatches():
    noStroke()
    fill(60, 60, 70)
    rect(0, 0, 600, 60)
    fill(229, 72, 77)
    rect(10, 10, 40, 40)
    fill(245, 166, 35)
    rect(60, 10, 40, 40)
    fill(46, 98, 255)
    rect(110, 10, 40, 40)

def draw():
    global brushR, brushG, brushB
    drawSwatches()

    # hover to pick a color
    if mouseY > 10 and mouseY < 50:
        if mouseX > 10 and mouseX < 50:
            brushR, brushG, brushB = 229, 72, 77
        elif mouseX > 60 and mouseX < 100:
            brushR, brushG, brushB = 245, 166, 35
        elif mouseX > 110 and mouseX < 150:
            brushR, brushG, brushB = 46, 98, 255

    if mousePressed and mouseY > 60:
        stroke(brushR, brushG, brushB)
        strokeWeight(brushWeight)
        line(pmouseX, pmouseY, mouseX, mouseY)

draw = draw
run()
