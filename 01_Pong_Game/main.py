from turtle import Screen
from paddle import Paddle
from ball import Ball
from scoreboard import ScoreBoard
import time

screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("Pong Game")
screen.tracer(0)

first_paddle = Paddle((350,0))
second_paddle = Paddle((-350,0))
ball = Ball()
scoreboard = ScoreBoard()

screen.listen()
screen.onkey(first_paddle.go_down, "Down")
screen.onkey(first_paddle.go_up, "Up")
screen.onkey(second_paddle.go_down, "s")
screen.onkey(second_paddle.go_up, "w")


game_is_on = True
while game_is_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()

    #detect right paddle misses
    if ball.xcor() > 380:
        ball.reset_position()
        scoreboard.l_point()

    # detect left paddle misses
    if ball.xcor() < -380:
        ball.reset_position()
        scoreboard.r_point()


    #collision with wall
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

    #collision with paddle
    if ball.distance(first_paddle) < 50 and  ball.xcor() > 320 or ball.distance(second_paddle) < 50 and  ball.xcor() < -320:
        ball.bounce_x()

screen.exitonclick()