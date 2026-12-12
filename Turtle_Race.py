from turtle import Turtle,Screen
import random

is_race_on=False

screen=Screen()
screen.setup(width=500,height=400)

useer_Bet = screen.textinput(title="Make yotr bet:", prompt="Which turtle will win ? Enter a color:")

colors=("red","blue","orange","yellow","green","purple")

y_positions=[-80,-40,0,40,80,120]
all_turtles=[]

for turtle_index in range(0,6):
    
    new_turtle=Turtle(shape="turtle")
    new_turtle.color(colors[turtle_index])
    new_turtle.penup()
    new_turtle.goto(x=-230,y=y_positions[turtle_index])
    all_turtles.append(new_turtle)
    
if useer_Bet:
    is_race_on=True
    
while is_race_on:
    
    for turtles in all_turtles:
        
        if turtles.xcor()>=230:
            winning_color=turtles.pencolor()
            
            is_race_on=False
            
            if winning_color== useer_Bet:
                print(f"You have Won. The winning turtle is {winning_color}")
                
            else:
                print(f"You have Lost. The winning turtle is {winning_color}")

        
        
        random_distance=random.randint(0,10)
        turtles.forward(random_distance)


screen.exitonclick()    