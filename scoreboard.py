from turtle import Turtle
FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.level = 1
        self.hideturtle()
        self.penup()
        self.goto(-280,250)
        self.update_score_broad()
        
    def update_score_broad(self):
        self.clear()  
        self.write(f"level: {self.level}",align='left',font=FONT)

    def increase_level(self):
        self.level += 1
        self.update_score_broad()

    def game_over(self):
        self.goto(0,0)
        self.write('GAMEOVER!!!',align='center',font=FONT)