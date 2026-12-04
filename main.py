import turtle
import random

screen = turtle.Screen()
screen.bgcolor("light blue")
screen.title("Catching a turtle")
timer = 30
score = 0
game_running = True
move_id = 0

score_writer = turtle.Turtle()
score_writer.hideturtle()
score_writer.penup()
score_writer.color("red")
score_writer.goto(-150,250)


timer_writer = turtle.Turtle()
timer_writer.hideturtle()
timer_writer.penup()
timer_writer.color("red")
timer_writer.goto(0,250)

turtle_instance = turtle.Turtle()
turtle_instance.shape("turtle")
turtle_instance.color("green")
turtle_instance.penup()
turtle_instance.speed(0)

def teleport():
    random_x = random.randint(-300,300)
    random_y = random.randint(-200,200)
    turtle_instance.goto(random_x,random_y)

def schedule_move():
    global move_id
    move_id += 1
    current_id = move_id
    def move_task():
        if game_running and current_id == move_id:
            teleport()
            schedule_move()
    screen.ontimer(move_task, 1000)

def increase_score(x,y):
    global score
    if not game_running:
        return

    score += 1
    score_writer.clear()
    score_writer.write(f"Score: {score}",align="center",font=("Arial",20,"bold"))
    teleport()
    schedule_move()


def count_down():
    global timer, game_running
    timer_writer.clear()
    timer_writer.write(f"Time: {timer}", align="center", font=("Arial", 20, "bold"))
    if timer>0:
        timer -= 1
        screen.ontimer(count_down, 1000)
    else:
        game_running = False
        turtle_instance.onclick(None)
        turtle_instance.hideturtle()
        timer_writer.clear()
        timer_writer.write("Game over!!!",align="center",font=("Arial", 20, "bold"))
        score_writer.goto(0,200)
        score_writer.clear()
        score_writer.write(f"Final Score: {score}",align="center",font=("Arial", 20, "bold"))

score_writer.write(f"Score: {score}",align="center",font=("Arial", 20, "bold"))
turtle_instance.onclick(increase_score)
schedule_move()
count_down()
screen.mainloop()

