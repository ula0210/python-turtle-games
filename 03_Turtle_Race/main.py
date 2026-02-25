from turtle import Turtle, Screen
import random

screen = Screen()
screen.setup(width = 500, height = 400)
user_bet = screen.textinput(title = "Make your bet", prompt = "Which turtle will win the race? Enter a color: ")
colors = ["red", "orange", "yellow", "green", "blue", "purple"]
y_positions = [-70, -40, -10, 20, 50, 80]

is_race_on = False

y = -120
turtles = []

for i in range(len(colors)):
    turtles.append(Turtle(shape = "turtle"))
    turtles[i].penup()
    turtles[i].color(colors[i])
    turtles[i].goto(x = -230,y = y_positions[i])
    turtles[i].speed(2)
    y += 40

if user_bet:
    is_race_on = True

index = 0
while is_race_on:
    for turtle in turtles:
        if turtle.xcor() > 230:
            is_race_on = False
            winning_color = turtle.pencolor()
            if winning_color == user_bet:
                print(f"You've won! The {winning_color} is the winner!")
            else:
                print(f"You've lost! The {winning_color} is the winner!")

        random_distance = random.randint(0,10)
        turtle.forward(random_distance)

screen.exitonclick()

