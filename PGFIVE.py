import pgzrun
from pygame import Rect
import random
WIDTH = 1000
HEIGHT = 500
w = 100
bar_thingy = Rect((10, 10),(800, w))
question_thingy_mabob = Rect((100, 125),(700, w))
answr_nwmbwr_1 = Rect((150, 250),(w*2, w))
anseer_nwmbwr_2 = Rect((375, 250),(w*2, w))
answaer_nwmbwr_3 = Rect((150, 375),(w*2, w))
ansuaeer_nwmbwr_4 = Rect((375, 375),(w*2, w))
skip_is_pain_2_create = Rect((600, 250), (w, w*2+25))
timer_box = Rect((825, 125),(w, w))
timem = random.randint(10, 30)

def draw(): 
    global w, timem
    screen.clear()
    screen.draw.filled_rect(bar_thingy, (20, 20, 20))
    screen.draw.filled_rect(question_thingy_mabob, (20, 20, 200))
    screen.draw.filled_rect(ansuaeer_nwmbwr_4, (2, 2, 20))
    screen.draw.filled_rect(answaer_nwmbwr_3, (2, 20, 2))
    screen.draw.filled_rect(anseer_nwmbwr_2, (20, 20, 2))
    screen.draw.filled_rect(answr_nwmbwr_1, (20, 2, 2))
    screen.draw.filled_rect(skip_is_pain_2_create, (20, 20, 200))
    screen.draw.filled_rect(timer_box, (20, 20, 20))
    screen.draw.textbox('Welcome To Testmaster!',bar_thingy,color = (200, 200, 200))
    screen.draw.textbox('Time left: {}'.format(timem),timer_box,color = (200, 200, 200))
    screen.draw.textbox('Welcome To Testmaster!',ansuaeer_nwmbwr_4,color = (20, 20, 200))
    screen.draw.textbox('Welcome To Testmaster!',answaer_nwmbwr_3,color = (20, 200, 20))
    screen.draw.textbox('Welcome To Testmaster!',anseer_nwmbwr_2,color = (200, 200, 20))
    screen.draw.textbox('Welcome To Testmaster!',answr_nwmbwr_1,color = (200, 20, 20))
def updatory_function_for_timem():
    global timem
    if timem > 0:
        timem -= 1
def update():
    global w, timem
    bar_thingy.x -= 1
    if bar_thingy.x <= -1000:
        bar_thingy.x = 1000

    
clock.schedule_interval(updatory_function_for_timem, 1)


pgzrun.go()
