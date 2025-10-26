
from turtle import *


title("PIYUSH RAJ ")
bgcolor("black")
speed(0)         
pensize(2)


pen_color = "#B8860B" 
fill_color = "#FFD700"

pencolor(pen_color)
fillcolor(fill_color)


s = 1.0
ox = 0
oy = 0


def P(x, y):
    penup()
    goto(ox + x * s, oy + y * s)
    pendown()



def draw_trunk_and_chest():
    
    
    P(-130, 150)
    seth(-120)
    begin_fill()
    circle(100 * s, 90)
    circle(280 * s, 10)
    circle(-120 * s, 90)
    circle(-60 * s, 150)
    circle(-30 * s, 60)
    seth(-120)
    circle(30 * s, 60)
    circle(55 * s, 150)
    circle(120 * s, 77)
    circle(-100 * s, 115)
    end_fill()

    # Mid trunk block
    P(0, 50)
    seth(20)
    begin_fill()
    circle(-50 * s, 80)
    circle(-200 * s, 70)
    circle(-50 * s, 60)
    seth(-20)
    circle(50 * s, 70)
    circle(205 * s, 70)
    circle(50 * s, 85)
    end_fill()

    # Lower trunk curl
    P(70, 10)
    seth(15)
    begin_fill()
    circle(90 * s, 120)
    seth(-52)
    circle(-90 * s, 110)
    end_fill()


def draw_eyes_and_tilak():
    """Eyes and the forehead marks (tilak)."""
    def eye():
        seth(-55)
        begin_fill()
        circle(20 * s, 120)
        seth(-90)
        circle(-17 * s, 165)
        end_fill()

    # left eye
    P(-100, 110)
    eye()

    # right eye
    P(40, 110)
    eye()

    # tilak dots / circles in middle
    def cir(r):
        begin_fill()
        circle(r * s)
        end_fill()

    P(0, 150)
    cir(10)
    P(-2, 125)
    cir(8)
    P(-4, 105)
    cir(5)


def draw_crown():
    """Crown layers at top of head."""
    P(-80, 200)
    seth(30)
    begin_fill()
    circle(-150 * s, 60)
    seth(141)
    circle(120 * s, 80)
    end_fill()

    P(-70, 225)
    seth(30)
    begin_fill()
    circle(-120 * s, 60)
    seth(141)
    circle(95 * s, 80)
    end_fill()

    P(-30, 280)
    seth(-120)
    begin_fill()
    circle(20 * s, 250)
    circle(-50 * s, 40)
    seth(-100)
    circle(50 * s, 42)
    circle(-15 * s, 240)
    end_fill()

    P(-5, 268)
    begin_fill()
    circle(9 * s)
    end_fill()


def draw_left_ear():
    P(-160, 130)
    seth(120)
    begin_fill()
    circle(70 * s, 60)
    circle(15 * s, 100)
    circle(90 * s, 30)
    circle(-15 * s, 40)
    circle(90 * s, 30)
    circle(20 * s, 100)
    seth(-130)
    circle(-20 * s, 100)
    circle(-90 * s, 30)
    circle(15 * s, 35)
    circle(-90 * s, 50)
    circle(-18 * s, 80)
    circle(-70 * s, 80)
    end_fill()

def draw_right_ear():
    P(140, 130)
    seth(60)
    begin_fill()
    circle(-70 * s, 60)
    circle(-15 * s, 100)
    circle(-90 * s, 30)
    circle(15 * s, 40)
    circle(-90 * s, 30)
    circle(-20 * s, 100)
    seth(-50)
    circle(20 * s, 100)
    circle(90 * s, 30)
    circle(-15 * s, 35)
    circle(90 * s, 50)
    circle(18 * s, 80)
    circle(70 * s, 80)
    end_fill()


def draw_belly():
    P(-130, -20)
    seth(-60)
    begin_fill()
    circle(-20 * s, 60)
    circle(150 * s, 50)
    circle(60 * s, 60)
    seth(175)
    circle(-70 * s, 70)
    circle(-132 * s, 50)
    circle(40 * s, 40)
    end_fill()


def draw_left_leg():
    P(-90, -250)
    seth(180)
    begin_fill()
    circle(-100 * s, 60)
    circle(20 * s, 90)
    circle(40 * s, 40)
    circle(20 * s, 60)
    circle(120 * s, 40)
    seth(178)
    circle(-120 * s, 40)
    circle(-25 * s, 60)
    circle(-50 * s, 50)
    circle(-30 * s, 90)
    circle(70 * s, 50)
    end_fill()


def draw_right_leg():
    P(120, -260)
    seth(15)
    begin_fill()
    circle(120 * s, 50)
    circle(20 * s, 90)
    circle(70 * s, 40)
    circle(120 * s, 40)
    circle(-60 * s, 60)
    circle(70 * s, 60)
    circle(20 * s, 90)
    seth(-120)
    circle(20 * s, 120)
    circle(40 * s, 50)
    circle(-70 * s, 40)
    seth(180)
    circle(65 * s, 40)
    circle(-35 * s, 40)
    circle(-17 * s, 120)
    seth(120)
    circle(-14 * s, 70)
    circle(-65 * s, 60)
    circle(40 * s, 70)
    circle(-115 * s, 50)
    circle(-60 * s, 20)
    circle(-15 * s, 98)
    circle(-110 * s, 50)
    end_fill()


def draw_left_hand():
    P(-170, -60)
    seth(180)
    begin_fill()
    circle(20 * s, 80)
    circle(-30 * s, 150)
    circle(20 * s, 80)
    seth(0)
    circle(-20 * s, 80)
    circle(32 * s, 170)
    circle(-20 * s, 80)
    end_fill()

    P(-205, -80)
    seth(75)
    begin_fill()
    circle(40 * s, 60)
    seth(-150)
    circle(40 * s, 60)
    seth(65)
    circle(-40 * s, 40)
    seth(-45)
    circle(-40 * s, 35)
    end_fill()


def draw_right_hand():
    P(240, -60)
    seth(180)
    begin_fill()
    circle(20 * s, 80)
    circle(-30 * s, 150)
    circle(20 * s, 80)
    seth(0)
    circle(-20 * s, 80)
    circle(32 * s, 170)
    circle(-20 * s, 80)
    end_fill()

    P(205, -80)
    seth(75)
    begin_fill()
    circle(40 * s, 60)
    seth(-150)
    circle(40 * s, 60)
    seth(65)
    circle(-40 * s, 40)
    seth(-45)
    circle(-40 * s, 35)
    end_fill()

penup()
goto(-180, -360)  
pendown()
pencolor("white")
write("Ganpati Bappa Morya!", font=("Arial", 20, "bold"))

def draw_full_ganesh():
    """Draw all parts in the correct order (complete figure)."""
    
    draw_trunk_and_chest()
    draw_eyes_and_tilak()
    draw_crown()
    draw_left_ear()
    draw_right_ear()
    draw_belly()
    draw_left_leg()
    draw_right_leg()
    draw_left_hand()
    draw_right_hand()
    hideturtle()


if __name__ == "__main__":
   
    draw_full_ganesh()

    done()
