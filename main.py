import time
from turtle import Screen
from player import Player
from car_manager import CarManager
# from car_manager import CarManager
# from scoreboard import Scoreboard


screen = Screen()
screen.setup(width=600, height=600)
screen.title("Turtle crossing")
screen.bgcolor("white")
screen.tracer(0)
player = Player()
screen.listen()
screen.onkey(player.go_up, 'Up')
cars = []
game_is_on = True
i = 0
while game_is_on:
    time.sleep(0.05)
    screen.update()
    if (i % 6 == 0):
        car = CarManager()
        cars.append(car)
    for x in cars:
        
        x.move()
        if x.distance(player) < 25:
            player.res()
        if player.ycor() >= 280:
            player.res()
    i += 1
    

