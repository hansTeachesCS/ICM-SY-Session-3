# Loops path · toolkit
# while loop and for loop
# Both loops draw the same eight swatches (top row: while, bottom row: for). In the while loop you update x yourself; forget x = x + 60 and the loop never ends. In the for loop, Python updates i.

from processing import *

def setup():
    size(600, 400)

def draw():
    background(245)

    # while loop (U3LA1.1)
    fill(46, 98, 255)
    x = 20
    while x < 500:
        rect(x, 20, 50, 50)
        x = x + 60

    # for loop (U3LA1.2)
    fill(245, 166, 35)
    for i in range(8):
        rect(20 + i * 60, 100, 50, 50)

draw = draw
run()
