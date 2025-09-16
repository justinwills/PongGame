from turtle import Turtle

ALIGNMENT = "center"
FONT = ('Courier', 80, 'normal')


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.l_score = 0
        self.r_score = 0
        self.color("white")
        self.speed("fastest")
        self.penup()
        self.hideturtle()
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()  # You need to clear everything first before updating the scores
        self.goto(-100, 180)
        self.write_score(self.l_score)
        self.goto(100, 180)
        self.write_score(self.r_score)

    def write_score(self, text):
        self.write(text, move=False, align=ALIGNMENT, font=FONT)

    def add_l_score(self):
        self.l_score += 1
        self.update_scoreboard()

    def add_r_score(self):
        self.r_score += 1
        self.update_scoreboard()
