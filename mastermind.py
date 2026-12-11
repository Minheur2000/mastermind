import tkinter as tk
from enum import Enum

# DEFINING CONSTS
class Colors(Enum):
    BLACK = 0
    WHITE = 1
    RED = 2
    GREEN = 3
    BLUE = 4
    YELLOW = 5

maxTries = 12
codeLength = 4

# setup window
window = tk.Tk()
window.title("Mastermind")
window.resizable(False, False)

# ASSETS
folder = "resources/"
def f(resource:str):
    return folder + resource

blackPawn = tk.PhotoImage(file=f("blackPawn.png")).subsample(2, 2)
whitePawn = tk.PhotoImage(file=f("whitePawn.png")).subsample(2, 2)
redPawn = tk.PhotoImage(file=f("redPawn.png")).subsample(2, 2)
greenPawn = tk.PhotoImage(file=f("greenPawn.png")).subsample(2, 2)
bluePawn = tk.PhotoImage(file=f("bluePawn.png")).subsample(2, 2)
yellowPawn = tk.PhotoImage(file=f("yellowPawn.png")).subsample(2, 2)

blackDot = tk.PhotoImage(file=f("blackPawn.png")).subsample(4, 4)
whiteDot = tk.PhotoImage(file=f("whitePawn.png")).subsample(4, 4)

grayedPawn = tk.PhotoImage(file=f("grayedPawn.png")).subsample(2, 2)
grayedDot = tk.PhotoImage(file=f("grayedPawn.png")).subsample(4, 4)

# GAME DATA
correctCode = [None, None, None, None]
currentInput = [None, None, None, None]
previousInputs = [] # filled with 12 null lists. they'll be filled when the
for i in range(0, 12):
    previousInputs.append(None)

# SETUP WINDOW
main = tk.Frame(window, bg="lightgray")
main.pack(fill="both", expand=True)

title = tk.Label(main, text="Mastermind", font=("Arial", 50), bg="lightgray")
title.pack()

computerCodeContainer = tk.Frame(main, bg="lightgray")
computerCodeContainer.pack()

computerCode1 = tk.Label(computerCodeContainer, image=grayedPawn)
computerCode1.pack(side="left")
computerCode2 = tk.Label(computerCodeContainer, image=grayedPawn)
computerCode2.pack(side="left")
computerCode3 = tk.Label(computerCodeContainer, image=grayedPawn)
computerCode3.pack(side="left")
computerCode4 = tk.Label(computerCodeContainer, image=grayedPawn)
computerCode4.pack(side="left")

window.mainloop()
