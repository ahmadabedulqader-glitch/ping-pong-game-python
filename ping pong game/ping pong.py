import turtle

# Windows---------------------------
window = turtle.Screen()
window.title("Ping Pong Game By AhmadTabbouq ") # العنوان 
window.setup(width=800,height=600) # حجم النافذه 
window.tracer(0) # Delay for update 
window.bgcolor(.1,.1,.1)

#Opject----------------------------------------------------------------------
#ball------------------
ball = turtle.Turtle()
ball.speed(0)
ball.shape("square") #شكل ل opject 
ball.color("white")
ball.shapesize(stretch_len=1,stretch_wid=1)
ball.goto(x=0,y=0) # start position
ball.penup()
ball_dx,ball_dy=1,1
ball_speed=.1





#center line-------------------
center_line = turtle.Turtle()
center_line.speed(0)
center_line.shape("square")
center_line.color("pink")
#the defult size = 20px --- we need 2px * 500px 
#this have to be 0.1 * 20px = 2px And 25 * 20px = 500px 
center_line.shapesize(stretch_len=0.1,stretch_wid=25) 
center_line.penup()
center_line.goto(0,0)

#player 1-------------------
player1 = turtle.Turtle()
player1.speed(0)
player1.color("red")
player1.shape("square")
player1.shapesize(stretch_len=1,stretch_wid=5)
player1.penup()
player1.goto(-350,0)
#player 2-------------------
player2 = turtle.Turtle()
player2.speed(0)
player2.color("blue")
player2.shape("square")
player2.shapesize(stretch_len=1,stretch_wid=5)
player2.penup()
player2.goto(+350,0)

#Score Text-------------------
score = turtle.Turtle()
score.speed(0)
score.shape("square")
score.color("white")
score.penup()
score.goto(0,270)
score.write("player 1 : 0 player 2 : 0",align="center",font=("courier",14,"normal"))
score.hideturtle() #hide the opject becose we need only the text

p1_score , p2_score = 0 , 0 


#Ball movement-------------------
player_speed = 20

def p1_move_up():
    player1.sety(player1.ycor() + player_speed )

def p1_move_down():
    player1.sety(player1.ycor() - player_speed )

def p2_move_up():
    player2.sety(player2.ycor() + player_speed )

def p2_move_down():
    player2.sety(player2.ycor() - player_speed )

#user input-------------------
window.listen() # Listen for keyboard input 
window.onkeypress(p1_move_up,"w") # player 1 move up
window.onkeypress(p1_move_down,"s") # player 1 move down
window.onkeypress(p2_move_up,"Up") # player 2 move up
window.onkeypress(p2_move_down,"Down") # player 2 move down


#Game loop--------------------------
while True:
    window.update()

    #ball movement------
    ball.setx(ball.xcor() + (ball_dx * ball_speed))
    ball.sety(ball.ycor() + (ball_dy * ball_speed))

    #ball & bordur 

    if(ball.ycor() > 280) :
        ball.sety(280)
        ball_dy *= -1
    if(ball.ycor() < -280) :
        ball.sety(-280)
        ball_dy *= -1
    
    #ball & player collision----------
    #collision with player 1----------
    if (ball.xcor() < -340 and ball.xcor() > -350 and ball.ycor() > (player1.ycor()-60) and ball.ycor()<(player1.ycor()+60)):
        ball.setx(-340)
        ball_dx *= -1

    #collision with player 2----------p
    if (ball.xcor() > 340 and ball.xcor() < 350 and ball.ycor() > (player2.ycor()-60) and ball.ycor()<(player2.ycor()+60)):
        ball.setx(340)
        ball_dx *= -1

        #score handling-------------------
    if(ball.xcor() > 390) :
            ball.goto(0,0)
            ball_dx *= -1 #invert x direction
            score.clear()
            p1_score += 1
            score.write(f"player1  :>{p1_score} player2  :>{p2_score}",align="center",font=("courier",14,"normal"))


    if(ball.xcor() < -390) :
            ball.goto(0,0)
            ball_dx *= -1 #invert x direction
            score.clear()
            p2_score += 1 
            score.write(f"player1  :>{p1_score} player2  :>{p2_score}",align="center",font=("courier",14,"normal"))


