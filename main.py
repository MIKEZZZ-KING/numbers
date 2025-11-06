import math
import tkinter.messagebox
import random
from tkinter import font
from tkinter import *

root = tkinter.Tk()
root.minsize(350,260)
root.title("Guess the Number Game")

number = random.randint(1,20)
def check_number():
    guess = entry_guess.get()
    guess = int(guess)
    if guess < number:
        tkinter.messagebox.showinfo('Your guess is too low, please try again! ')
    elif guess > number:
        tkinter.messagebox.showinfo('Your guess is too high, please try again! ')
    elif guess == number:
        tkinter.messagebox.showinfo('Congratulations, you guessed it! ') 
    else:
        tkinter.messagebox.showinfo('Invalid input, try again! ') 
def btn_confirm(): 
    myName = entry_name.get()
    tkinter.messagebox.showinfo("Well," + myName + "I am thinking of a number between 1 and 20") 
     

label = Label(root, text = "Welcome to our game")
label.pack()
name = Label(text = "What's your name:? ")
name.place(x = 10, y = 30)
entry_name = Entry(root, width = 20, bg = "white")
entry_name.place(x = 10, y = 50)
okay_btn = Button(root, text = "Okay",  width = 3, bg = "white", command = btn_confirm)
okay_btn.place(x = 250, y = 50)
guess = Label(text = "Take a guess: ")
guess.place(x = 10, y = 100)
entry_guess = Entry(root, width = 5, bg = "white")
entry_guess.place(x = 100, y = 100)
guess_btn = Button(root, text = "Guess", width = 3, bg = "white", command = check_number)
guess_btn.place(x = 250, y = 100)





root.mainloop()
# app_font = font.Font(size = 25)
# game_title = Label(text = "Welcome to our game", font = app_font, fg = "grey")
# game_title.pack()

# winner_label = Label(text = "Let's Start the Game...", fg = "white", font = app_font, pady = 7)
# winner_label.pack()

# input_frame = Frame(root)
# input_frame.pack()



# the_number = random.randint(1, 20)
# guess = 0

# print(the_number)
# minPossible = 0
# maxPossible = 100

# while guess != the_number:
#     guess = int(input("I am thinking of a number between 1 and 20, guess the number Michael: "))
#     if guess > the_number:
#         print("Player, guess lower...\n")
#         if guess < maxPossible:
#             maxPossible = guess - 1
#     elif guess < the_number:
#         print("Player, guess higher...\n")
#         if guess > minPossible:
#             minPossible = guess + 1
#     else:
#         print("Game Over! The number was", the_number, "The Player wins!")
#         break

#     guess = random.randint(minPossible, maxPossible)

#     if guess > the_number:
#         print("Computer, guess lower...\n")
#         maxPossible = guess - 1
#     elif guess < the_number:
#         print("Computer, guess higher...\n")
#         minPossible = guess + 1
#     else:
#         print("Game Over! The number was", the_number,"The Computer wins!")


# print("Thank you for playing")










