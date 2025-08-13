from turtle import Turtle
STARTING_POSITION = (0, -280)
MOVE_DISTANCE = 10
FINISH_LINE_Y = 280


class Player(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.penup()
        self.color("black")
        self.goto(STARTING_POSITION)
        self.setheading(90)
        self.y = -280
    
    def go_up(self):
        self.move()
        self.goto(0, self.y)

    def move(self):
        self.y += MOVE_DISTANCE
    
    def res(self):
        self.y = -280
        self.goto(STARTING_POSITION)



