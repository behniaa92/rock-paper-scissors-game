import tkinter as tk
import requests as req
from PIL import ImageTk, Image
from io import BytesIO
from random import choice

my_app = tk.Tk()
my_app.geometry('500x500')
my_app.title('rock paper scissors')
my_app.configure(bg='white')

your_score = 0
bot_score = 0

address_picture = 'https://rps-shartbandi.com/wp-content/uploads/2024/01/Untitled-design.jpg'
address_picture = (Image.open(BytesIO((req.get(address_picture)).content))).convert('RGBA')

your_rock = address_picture.crop((133, 64, 267, 198)).resize((80, 80))
your_paper = address_picture.crop((52, 200, 188, 336)).resize((80, 80))
your_scissors = address_picture.crop((212, 200, 348, 336)).resize((80, 80))
your_rockTk, your_paperTk, your_scissorsTk = ImageTk.PhotoImage(your_rock),\
ImageTk.PhotoImage(your_paper), ImageTk.PhotoImage(your_scissors)

robot_rock = address_picture.crop((133, 64, 267, 198)).resize((80, 80)).rotate(180)
robot_paper = address_picture.crop((52, 200, 188, 336)).resize((80, 80)).rotate(180)
robot_scissors = (address_picture.crop((212, 200, 348, 336))).resize((80, 80)).rotate(180)
robot_rockTk, robot_paperTk, robot_scissorsTk = ImageTk.PhotoImage(robot_rock),\
ImageTk.PhotoImage(robot_paper), ImageTk.PhotoImage(robot_scissors)

def reset(event=None):

    global your_score, bot_score

    for Z in my_app.winfo_children():
        Z.destroy()

    round()

def round():

    text = tk.Label(my_app, text='The lower beads are for you.',\
    font=('arial', 20), bg='white', fg='black')
    text.pack(pady=(20, 0))

    score = tk.Label(my_app, text=f'your_score {your_score} | {bot_score} bot_score',\
    font=('arial', 15), bg='white', fg='black')
    score.pack(pady=(20, 0))

    robot_menu = tk.Frame(my_app, bg='white')
    robot_menu.pack(side='top', pady=20)

    picture_robot_rockTk = tk.Label(robot_menu, image=robot_rockTk, bg='white')
    picture_robot_rockTk.pack(side='left', padx=20)

    picture_robot_paperTk = tk.Label(robot_menu, image=robot_paperTk, bg='white')
    picture_robot_paperTk.pack(side='left', padx=20)

    picture_robot_scissorsTk = tk.Label(robot_menu, image=robot_scissorsTk, bg='white')
    picture_robot_scissorsTk.pack(side='left', padx=20)

    your_menu = tk.Frame(my_app, bg='white')
    your_menu.pack(side='bottom', pady=(0, 20))

    your_your_rockTk = tk.Label(your_menu, image=your_rockTk, bg='white')
    your_your_rockTk.pack(side='left', padx=20)

    your_your_paperTk = tk.Label(your_menu, image=your_paperTk, bg='white')
    your_your_paperTk.pack(side='left', padx=20)

    your_your_scissorsTk = tk.Label(your_menu, image=your_scissorsTk, bg='white')
    your_your_scissorsTk.pack(side='left', padx=20)

    def app_rock(event):

        global your_score, bot_score

        your_your_paperTk.pack_forget()
        your_your_scissorsTk.pack_forget()

        robot_selection = choice(['rock', 'paper', 'scissors'])

        if robot_selection == 'rock':

            text.config(text='You neither won nor lost.')
            picture_robot_paperTk.pack_forget()
            picture_robot_scissorsTk.pack_forget()

        elif robot_selection == 'paper':

            bot_score += 1
            text.config(text='you lost')
            picture_robot_rockTk.pack_forget()
            picture_robot_scissorsTk.pack_forget()

        elif robot_selection == 'scissors':

            your_score += 1
            text.config(text='you won')
            picture_robot_rockTk.pack_forget()
            picture_robot_paperTk.pack_forget()

        repeat = tk.Button(my_app, text='restart',\
        highlightbackground='white', command=reset)
        repeat.pack()

    def app_paper(event):

        global your_score, bot_score

        your_your_rockTk.pack_forget()
        your_your_scissorsTk.pack_forget()

        robot_selection = choice(['rock', 'paper', 'scissors'])

        if robot_selection == 'rock':

            your_score += 1
            text.config(text='you won')
            picture_robot_paperTk.pack_forget()
            picture_robot_scissorsTk.pack_forget()

        elif robot_selection == 'paper':

            text.config(text='You neither won nor lost.')
            picture_robot_rockTk.pack_forget()
            picture_robot_scissorsTk.pack_forget()

        elif robot_selection == 'scissors':

            bot_score += 1
            text.config(text='you lost')
            picture_robot_rockTk.pack_forget()
            picture_robot_paperTk.pack_forget()

        repeat = tk.Button(my_app, text='restart',\
        highlightbackground='white', command=reset)
        repeat.pack()

    def app_scissors(event):

        global your_score, bot_score

        your_your_rockTk.pack_forget()
        your_your_paperTk.pack_forget()

        robot_selection = choice(['rock', 'paper', 'scissors'])

        if robot_selection == 'rock':

            bot_score += 1
            text.config(text='you lost')
            picture_robot_paperTk.pack_forget()
            picture_robot_scissorsTk.pack_forget()

        elif robot_selection == 'paper':

            your_score += 1
            text.config(text='you won')
            picture_robot_rockTk.pack_forget()
            picture_robot_scissorsTk.pack_forget()

        elif robot_selection == 'scissors':

            text.config(text='You neither won nor lost.')
            picture_robot_rockTk.pack_forget()
            picture_robot_paperTk.pack_forget()

        round_button = tk.Button(my_app, text='restart',\
        highlightbackground='white', command=reset)
        round_button.pack()

    your_your_rockTk.bind('<Button-1>', app_rock)
    your_your_paperTk.bind('<Button-1>', app_paper)
    your_your_scissorsTk.bind('<Button-1>', app_scissors)

round()
my_app.mainloop()