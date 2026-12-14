# Build · 1:25
# Interactive Drawing App: full answer key
# Every checkpoint in one sketch. Click a swatch to pick its color (collision + click), drag below the bar to paint, c clears, + and - change size. Swatches survive the clear because drawSwatches() runs every frame. The dot at the right previews color and size.

from processing import *

brushR = 11
brushG = 34
brushB = 101
brushWeight = 6

def mouseInside(x, y, w, h):
    return (mouseX > x and mouseX < x + w
            and mouseY > y and mouseY < y + h)

def setColor(r, g, b):
    global brushR, brushG, brushB
    brushR = r
    brushG = g
    brushB = b

def drawSwatches():
    noStroke()
    fill(60, 60, 70)
    rect(0, 0, 600, 60)
    fill(229, 72, 77)
    rect(10, 10, 40, 40)
    fill(245, 166, 35)
    rect(60, 10, 40, 40)
    fill(48, 164, 108)
    rect(110, 10, 40, 40)
    fill(46, 98, 255)
    rect(160, 10, 40, 40)
    # preview dot: current color and size
    fill(brushR, brushG, brushB)
    d = min(brushWeight + 4, 44)
    ellipse(570, 30, d, d)

def setup():
    size(600, 400)
    background(245)

def draw():
    drawSwatches()
    if mousePressed and mouseY > 60:
        stroke(brushR, brushG, brushB)
        strokeWeight(brushWeight)
        line(pmouseX, pmouseY, mouseX, mouseY)

def mousePressed():
    if mouseInside(10, 10, 40, 40):
        setColor(229, 72, 77)
    elif mouseInside(60, 10, 40, 40):
        setColor(245, 166, 35)
    elif mouseInside(110, 10, 40, 40):
        setColor(48, 164, 108)
    elif mouseInside(160, 10, 40, 40):
        setColor(46, 98, 255)

def keyPressed():
    global brushWeight
    if key == 'c':
        background(245)
    elif key == '+' or key == '=':
        brushWeight = brushWeight + 2
    elif key == '-':
        brushWeight = max(1, brushWeight - 2)

draw = draw
mousePressed = mousePressed
keyPressed = keyPressed
run()
