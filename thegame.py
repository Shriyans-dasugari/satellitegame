import pgzrun
import random
import time

WIDTH = 800
HEIGHT = 600
TITLE = 'Welcome to the connecting the sattalite game ! connent them as ast as possible'
satellites = []
numberofsatellite = 8

def createsatellites():
    for i in range(0,numberofsatellite):
        satellite = Actor('satalite.png')
        satellite.pos = random.randint(50,750),random.randint(50,550)
        satellites.append(satellite)
        

def draw():
    screen.blit('space.png',(0,0))
    for i in satellites:
        i.draw()

createsatellites()


pgzrun.go()
    