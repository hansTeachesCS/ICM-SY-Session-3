# PRIMM · Option 2: Make
# Walk Signal: and + or
# Example for the Make option. The light is red on the left third of the canvas. The walk signal shows only when the light is red and the mouse is pressed (and). The warning flashes if the light is yellow or the w key is held (or).

from processing import *

def setup():
    size(600, 400)

def draw():
    background(40)
    fill(30)
    rect(250, 40, 100, 320)

    isRed = mouseX < 200
    isYellow = mouseX >= 200 and mouseX < 400

    fill(80)
    if isRed:
        fill(229, 72, 77)
    ellipse(300, 110, 70, 70)

    fill(80)
    if isYellow:
        fill(245, 190, 40)
    ellipse(300, 200, 70, 70)

    fill(80)
    if not isRed and not isYellow:
        fill(48, 164, 108)
    ellipse(300, 290, 70, 70)

    # walk signal: red AND pressed
    if isRed and mousePressed:
        fill(255)
        rect(420, 150, 120, 60)

    # warning: yellow OR the w key held
    if isYellow or (keyPressed and key == 'w'):
        fill(245, 166, 35)
        triangle(80, 330, 120, 260, 160, 330)

draw = draw
run()
