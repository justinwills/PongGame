# https://www.javatpoint.com/create-a-pong-game-using-turtle-in-python
from turtle import Screen
from paddle import Paddle
from ball import Ball
import time
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("Pong Game")
screen.tracer(0)

r_paddle = Paddle((350, 0))
l_paddle = Paddle((-350, 0))
paddles = [r_paddle, l_paddle]
ball = Ball()
scoreboard = Scoreboard()

screen.listen()
screen.onkeypress(r_paddle.go_up, "Up")
screen.onkeypress(r_paddle.go_down, "Down")
screen.onkeypress(l_paddle.go_up, "w")
screen.onkeypress(l_paddle.go_down, "s")

game_is_on = True
while game_is_on:
    time.sleep(ball.move_speed)
    screen.update()
    # line = Turtle()
    # line.goto(0, 300)
    # line.setheading(270)
    # for i in range(15):
    #     line.pendown()
    #     line.forward(20)
    #     line.penup()
    #     line.forward(20)
    ball.move()

    # Detect collision with the wall
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_wall()

    # Detect collision with the paddle
    if ball.distance(r_paddle) < 50 and ball.xcor() > 320 or ball.distance(l_paddle) < 50 and ball.xcor() < -320:
        ball.bounce_paddle()

    # Detect ball out of right bounds
    if ball.xcor() < -380:
        ball.reset()
        scoreboard.add_r_score()

    elif ball.xcor() > 380:
        ball.reset()
        scoreboard.add_l_score()

    # Detect ball out of left bounds

screen.exitonclick()
