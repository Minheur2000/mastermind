import tkinter as tk
from enum import Enum
from dataclasses import dataclass

# DEFINING CONSTS
class Colors(Enum):
    BLACK = 0
    WHITE = 1
    RED = 2
    GREEN = 3
    BLUE = 4
    YELLOW = 5
@dataclass
class Response:
    correct:int # amount of good color, good place
    placement:int # amount of good color, wrong placement
bgColor = "#C4C4C4"
# TODO: check usefulness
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
colorLinked = [blackPawn, whitePawn, redPawn, greenPawn, bluePawn, yellowPawn]

blackDot = tk.PhotoImage(file=f("blackPawn.png")).subsample(4, 4)
whiteDot = tk.PhotoImage(file=f("whitePawn.png")).subsample(4, 4)

grayedPawn = tk.PhotoImage(file=f("grayedPawn.png")).subsample(2, 2)
grayedDot = tk.PhotoImage(file=f("grayedPawn.png")).subsample(4, 4)

# GAME DATA
correctCode: list[Colors | None] = [None] *4 # the colors of the right code
correctCodeNodes: list[tk.Label | None] = [None] *4 # the elements of the code : change them once game finish to reveal

currentInput: list[Colors | None] = [None] *4 # current 4 colors inputted or None if not inputted
inputNodes: list[tk.Button | None] = [None] *4 # nodes of the input - change when user changes it

previousInputs: list[list[Colors | None] | None] = [None] *12 # filled with 12 lists of the colors
previousNodes: list[list[tk.Label | None] | None] = [None] *12 # stores the actual nodes to update when the color changes
previousResponses: list[Response | None] = [None] *12 # stores the response for the guesses
previousResponsesNodes: list[list[tk.Label | None] | None] = [None] *12 # stores the actual nodes to display response

### SETUP WINDOW ###
# setup main container
main = tk.Frame(window, bg=bgColor)
main.pack(fill="both", expand=True)

### DEF RUNTIMES ###
def change_color(which:int, color:Colors):
    pass
def color_dialog(which:int):
    # def dialog
    dialog = tk.Toplevel(window, bg=bgColor)
    dialog.title("Change color")
    dialog.transient(window)
    # def buttons
    for color in Colors:
        tk.Button(dialog, image=colorLinked[color.value], bg=bgColor, command=lambda: change_color(which, color)).pack()

# mk title
title = tk.Label(main, text="Mastermind", font=("Arial", 50), bg=bgColor)
title.pack(pady=(0, 20)) # padding 20px under

# container for the correct code
tk.Label(main, text="Correct code: ", bg=bgColor).pack()
correctCodeContainer = tk.Frame(main, bg=bgColor)
correctCodeContainer.pack(pady=(0, 40)) # separate from tries
for i in range(4): # CREATE 4 correct code nodes
    node = tk.Label(correctCodeContainer, image=grayedPawn, bg=bgColor)
    node.pack(side="left")
    correctCodeNodes[i] = node # add to list to be able to update

for i in range(12): # fill 12 null previous inputs and 12 previous try nodes
    container = tk.Frame(main, bg=bgColor) # mk inner container - then voided
    container.pack(pady=(0, 7))
    containerList: list[tk.Label | None] = [None] *4 # stores the colors to be able to update
    for y in range(4): # Create 4 individuals color nodes
        node = tk.Label(container, image=grayedPawn, bg=bgColor)
        node.pack(side="left")
        containerList[y] = node # store to container list
    previousNodes[i] = containerList # store container list in main list
    # add computer response dots
    responseGrid = tk.Frame(container, bg=bgColor) # mk sub-inner container : in 'container', right to the main color dots
    responseGrid.pack(padx=(5, 0))
    responsesList: list[tk.Label | None] = [None] * 4
    # create the grid
    mainIndex = 0
    for l in range(2): # lines
        for c in range(2): # columns
            node = tk.Label(responseGrid, image=grayedDot, bg=bgColor)
            node.grid(row=l, column=c)
            responsesList[mainIndex] = node
            mainIndex += 1
    previousResponsesNodes[i] = responsesList

# input panel
tk.Label(main, text="Guess (click): ", bg=bgColor).pack()
inputContainer = tk.Frame(main, bg=bgColor)
inputContainer.pack(pady=(5, 0))
for i in range(4): # input nodes
    node = tk.Button(inputContainer, image=grayedPawn, bg=bgColor, command=lambda: color_dialog(i))
    node.pack(side="left")
    inputNodes[i] = node

### RUN GAME ###
window.mainloop()
