# Check-in · 9:00
# Two Bars: map() vs. no map()
# The FigJam blue-sticky sketch. Top bar uses mouseX straight as the hue, so past 255 Pickcode wraps the color. Bottom bar maps 0 to width into 0 to 255 and passes through the rainbow once. Only one line differs.

from processing import *

def setup():
    size(600, 220)
    background(220)
    colorMode(HSB, 255)

def draw():
    noStroke()

    # top bar: raw mouseX as the hue
    fill(mouseX, mouseX, 255)
    rect(mouseX, height / 2 - 50, 5, 50)

    # bottom bar: mouseX mapped into 0 to 255
    c = map(mouseX, 0, width, 0, 255)
    fill(c, c, 255)
    rect(mouseX, height / 2 + 50, 5, 50)

draw = draw
run()
