# Warm-up · 9:15
# Replicate the Image: sample solution
# One way to recreate the reference image. Coordinates are approximate; the point is shapes and composition. Draw order matters: the ellipse goes behind the rectangle, and the line goes last so it crosses everything. If beginShape() gives trouble in Pickcode, build the last shape from two triangles.

from processing import *

def setup():
    size(320, 440)

def draw():
    background(220)
    stroke(0)
    strokeWeight(1)
    fill(255)

    ellipse(48, 50, 34, 34)                            # small circle, top left
    quad(90, 75, 130, 18, 232, 40, 178, 95)            # parallelogram
    ellipse(155, 140, 230, 110)                        # big ellipse
    ellipse(250, 112, 30, 30)                          # small circle, right
    rect(35, 188, 140, 205)                            # tall rectangle
    rect(80, 290, 40, 40)                              # square inside it
    triangle(157, 268, 242, 180, 258, 300)             # triangle

    beginShape()                                       # irregular shape
    vertex(198, 303)
    vertex(215, 330)
    vertex(265, 315)
    vertex(258, 395)
    vertex(188, 348)
    endShape(CLOSE)

    line(40, 85, 305, 290)                             # crossing line, on top

draw = draw
run()
