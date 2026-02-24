import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

player = Player()
car_manager = CarManager()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(player.move, "Up")


x = 310
y = 0

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()

    #Moving cars
    car_manager.create_car()
    car_manager.move()

    #Detect collision with car
    for car in car_manager.all_cars:
        if player.distance(car) < 25:
            scoreboard.game_over()
            game_is_on = False

    #Detect passing whole road
    if player.ycor() > 280:
        time.sleep(2)
        player.reset_position()
        car_manager.increase_speed()
        scoreboard.update_level()
screen.exitonclick()