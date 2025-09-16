from turtle import Turtle


class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.penup()
        self.move_speed = 0.05
        self.x_move = 10
        self.y_move = 10

    def move(self):
        new_x = self.xcor() + self.x_move
        new_y = self.ycor() + self.y_move
        self.goto(new_x, new_y)

    def bounce_wall(self):
        self.y_move *= -1  # Make the y_move become -10, therefore it will change the angle

    def bounce_paddle(self):
        self.x_move *= -1  # Make the x_move become -10, therefore it will change the angle
        # self.move_speed *= 0.9

    def reset(self):
        self.goto(0, 0)
        self.bounce_paddle()  # We want the ball to go to opposite direction at the x-axis
