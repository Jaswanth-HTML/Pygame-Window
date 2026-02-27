import pygame as py

py.init()

screen = py.display.set_mode((500, 500))

done = False

while not done:

    for event in py.event.get():
        if event.type == py.QUIT:
            py.quit()
    
    py.display.flip()