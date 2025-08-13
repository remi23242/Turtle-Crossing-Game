from turtle import Turtle
import random
COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10


class CarManager(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.color(random.choice(COLORS))
        self.shape("square")
        self.shapesize(stretch_wid=1, stretch_len=2)
        self.start_x = 300
        self.random_y = random.randint(-260, 260)
        self.goto(self.start_x, self.random_y)
    
    def move(self):
        self.start_x -= STARTING_MOVE_DISTANCE
        self.goto(self.start_x, self.random_y)

        

    
