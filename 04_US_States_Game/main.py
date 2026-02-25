import turtle
import pandas
screen = turtle.Screen()
screen.title("U.S States Game")
image = "blank_states_img.gif"
screen.addshape(image)

turtle.shape(image)

data = pandas.read_csv("50_states.csv")

guessed_states = []
all_states = data["state"].to_list()

while len(guessed_states) < 50:
    answer_state = screen.textinput(f"{len(guessed_states)}/50 States Correct",
                                    prompt="What's another state's name?").title()
    if answer_state == "Exit":
        states_to_learn = [state for state in all_states if state not in guessed_states]
        df = pandas.DataFrame({"States to learn": states_to_learn})
        df.to_csv("learn.csv")
        break

    if answer_state in all_states:
        guessed_states.append(answer_state)
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        x = data[data["state"] == answer_state].x.item()
        y = data[data["state"] == answer_state].y.item()
        t.goto(x,y)
        t.write(f"{data[data['state'] == answer_state].state.item()}")










