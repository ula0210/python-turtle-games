from turtle import Turtle
FONT = ("Courier", 20, "bold")


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.hideturtle()
        self.goto(-270,260)
        self.level = 1
        self.update_text()

    def update_text(self):
        self.clear()
        self.write(f"Level: {self.level}", align="left", font=FONT)

    def update_level(self):
        self.level += 1
        self.update_text()

    def game_over(self):
        self.goto(0,0)
        self.write(f"GAME OVER!", align="center", font=FONT)

