
from turtle import Turtle, Screen
import pandas
import pandas as p
import time
data = p.read_csv("50_states.csv")
s = Screen()
s.title("States Guessing Game")
s.setup(700,500)
t = Turtle()
s.register_shape("blank_states_img.gif")
t.shape("blank_states_img.gif")
font = ("Arial", 25, "Normal")
lst = []
game = True

while game:
    time.sleep(0.5)
    ask = s.textinput(f"Total states {len(lst)}/50", "What's the state name?").title()

    if ask == "Exit":
        missed = [i for i in data.state if i not in lst]
        new_csv = pandas.DataFrame(missed)
        new_csv.to_csv("Missed_states.csv")
        break

    for d in data["state"]:
        if d == ask and ask not in lst:
            x = data.x[data.state == d].to_list()
            y = data.y[data.state == d].to_list()
            new = Turtle()
            new.hideturtle()
            new.penup()
            new.goto(x[0],y[0])
            new.write(f"{ask}")
            lst.append(ask)

            if len(lst) == 50:
                game = False
                t.write(f"Congrats on guessing all the states! ", font=("Arial", 24, "Normal"))


s.exitonclick()