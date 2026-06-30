from tkinter import *
import random

root = Tk()
root.geometry("1000x1000")
root.title("System 1")

ball_x = 0
ball_y = 2
Score = 0

Game_overs = False
Game_start = False



Moving_right = False
Moving_left = False


# Removed fixed width/height so it can adapt dynamically to the window size
cans = Canvas(root,bg="White")

canvas_width = cans.winfo_width()
canvas_height = cans.winfo_height()

Random_num = [0.5,-0.5]

Restart = Button(root,text="Restart", bg="Dark blue",fg="Dark red",pady=10,padx=10,font=("Agency FB",24, "bold"))
Start = Button(root,text="Start",bg="Dark blue",fg="Dark red",pady=10,padx=10,font=("Agency FB",24, "bold"))

def Starting():
    global Ball, Player,Score_text
    Start.place_configure(relx=1,rely=1)
    Ball = cans.create_oval(300,200,200,100,fill="dark blue",outline="Black")
    Player = cans.create_rectangle(150,700,450,650,fill="Black",outline="Blue")
    Score_text = cans.create_text(50,80,text="Score = "+str(Score),font=("Agency FB",20))
    Start.place_forget()
    Game_Over()
    
def ball_move(event=None):
    global Ball, ball_position, ball_x, ball_y,Score,Score_text,Game_start
    Game_start = True

    ball_position = cans.coords(Ball)
    
    root.after(1, ball_move)
    Player_position = cans.coords(Player)
    if Game_start == True:
        cans.move(Ball, ball_x, ball_y)
    root.unbind("<space>")
    
    # paddle collision
    if (ball_position[2] >= Player_position[0]
        and ball_position[0] <= Player_position[2]
        and ball_position[3] >= Player_position[1]
        and ball_position[1] <= Player_position[3]):

        ball_y = -abs(ball_y)
        ball_x = random.choice(Random_num)
        Score += 1
        cans.itemconfig(Score_text, text="Score = " + str(Score))


    # top wall
    if ball_position[1] <= 0:
        ball_y = abs(ball_y)

    # side walls
    if ball_position[0] <= 0:
        ball_x = abs(ball_x)

    # Added a check to ensure canvas is initialized (> 1) before calculating the boundary bounce
    if cans.winfo_width() > 1 and ball_position[2] >= cans.winfo_width():
        ball_x = -abs(ball_x)

def Update():
    global Moving_left,Moving_left
    if Moving_right:
        cans.move(Player, 8, 0)

    if Moving_left:
        cans.move(Player, -8, 0)

    root.after(10, Update)

def Game_Over():
    global Game_overs, Game, Game_start

    ball_position = cans.coords(Ball)

    if not Game_overs and ball_position[3] >= cans.winfo_height():
        Game_overs = True
        print("game")

        Game = cans.create_text(
            500,
            500,
            text="GAME OVER",
            font=("comic sans", 40, "bold"))

        Restart.place(relx=0.5, rely=0.6, anchor="center")
        Game_start = False

    root.after(10, Game_Over)

def Reset():
    global Ball, Player,ball_position,Score,Game_overs
    Game_overs = False
    cans.coords(Ball,300,200,200,100)
    cans.coords(Player,150,700,450,650)
    Restart.place_forget()
    cans.coords(Game,10000,1000)
    Score = 0






        



    


def Right_press(event):
    global Moving_right
    Moving_right = True
def right_release(event):
    global Moving_right
    Moving_right = False
def Left_press(event):
    global Moving_left
    Moving_left = True
def left_release(event):
    global Moving_left
    Moving_left = False




root.bind("<Right>",Right_press)
root.bind("<space>", ball_move)
root.bind("<Left>",Left_press)

root.bind("<KeyPress-Right>", Right_press)
root.bind("<KeyRelease-Right>", right_release)

root.bind("<KeyPress-Left>", Left_press)
root.bind("<KeyRelease-Left>", left_release)



Start.config(command=Starting)
Start.place(relx=0.5,rely=0.5,anchor="center")

# Configured grid configurations to dynamically scale weights with window resizing
root.grid_rowconfigure(0, weight=1)
root.grid_columnconfigure(0, weight=1)
cans.grid(row=0,column=0, sticky="nsew")

Restart.config(command=Reset)


Update()
root.mainloop()