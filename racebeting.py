import random
from turtle import Turtle , Screen


con=True
colors = ["red", "blue", "green", "orange", "purple", "yellow"]
all=[]
y_postiosn=-250

screen=Screen()
bet=screen.textinput("BET",prompt="enter the color")
for i in range(6):
    tim =  Turtle(shape="turtle")
    tim.color(colors[i])
    tim.penup()
    tim.goto(-370, y_postiosn)
    tim.pendown()
    y_postiosn+=100

    all.append(tim)
while con:
    for i in all:
        i.forward(random.randint(0,5))
        x= i.xcor()

        if x>=350 :
            con=False
            winning_color = i.pencolor()
            if bet == winning_color:
               print("won")
            else:
                print("lost")
            break





screen.exitonclick()
