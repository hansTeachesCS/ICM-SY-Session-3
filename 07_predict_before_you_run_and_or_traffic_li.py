# PRIMM · 9:40
# Predict Before You Run: and / or traffic light
# The PRIMM predict sketch, ready to run. Red needs both conditions (and). Green needs either one (or). Both can be on at once: mouse top-left while pressed. Neither is on: mouse bottom-left or in the middle, not pressed.

from processing import *

def setup():
    size(600, 400)

def draw():
    background(40)
    fill(30)
    rect(250, 40, 100, 320)

    fill(80)
    if mouseX < 200 and mouseY < 200:
        fill(229, 72, 77)
    ellipse(300, 110, 70, 70)

    fill(80)
    if mouseX > 400 or mousePressed:
        fill(48, 164, 108)
    ellipse(300, 290, 70, 70)

draw = draw
run()
