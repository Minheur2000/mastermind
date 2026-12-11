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
correctCode: list[Colors | None] = [None] *4
correctCodeNodes: list[tk.Label | None] = [None] *4
currentInput: list[Colors | None] = [None] *4
inputNodes: list[tk.Label | None] = [None] *4
previousInputs: list[list[Colors | None] | None] = [None] *12 # filled with 12 lists of the colors
previousNodes: list[list[tk.Label | None] | None] = [None] *12 # stores the actual nodes to update when the color changes

# SETUP WINDOW
main = tk.Frame(window, bg="lightgray")
main.pack(fill="both", expand=True)

title = tk.Label(main, text="Mastermind", font=("Arial", 50), bg="lightgray")
title.pack()

computerCodeContainer = tk.Frame(main, bg="lightgray")
computerCodeContainer.pack()

# SETUP GAME
for i in range(4): # CREATE 4 correct code nodes
    node = tk.Label(computerCodeContainer, image=grayedPawn)
    node.pack(side="left")
    correctCodeNodes[i] = node

for i in range(12): # fill 12 null previous inputs and 12 previous try nodes
    container = tk.Frame(main)
    container.pack()
    containerList: list[tk.Label | None] = [None] *4
    for y in range(4): # Create 4 individuals color nodes
        node = tk.Label(container, image=grayedPawn)
        node.pack(side="left")
        containerList[y] = node
    previousNodes[i] = containerList # add list of colors to list :)

# RUN GAME
window.mainloop()
