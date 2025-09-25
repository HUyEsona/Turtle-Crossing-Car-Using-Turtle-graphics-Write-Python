import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

KEY_BLIND = ('w','s','a','d') #up,down,left,right

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)
screen.listen()
player = Player()
car_manager = CarManager()
score_broad = Scoreboard()

screen.onkeypress(player.go_up,KEY_BLIND[0])
screen.onkeypress(player.go_down,KEY_BLIND[1])
screen.onkeypress(player.go_left,KEY_BLIND[2])
screen.onkeypress(player.go_right,KEY_BLIND[3])

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    car_manager.create_cars()
    car_manager.move_car()

    #detect collision with car
    for car in car_manager.all_cars:
        if car.distance(player) < 20:
            game_is_on = False
            score_broad.game_over()

    #detect turtle cross the other side
    if player.is_at_finish_line():
        player.go_to_start()
        car_manager.level_up()
        score_broad.increase_level()



screen.exitonclick()