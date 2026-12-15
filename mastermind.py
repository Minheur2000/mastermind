import tkinter as tk # UI lib
import random
import math
# data
from enum import Enum
from dataclasses import dataclass
from fractions import Fraction # scaler for imgs
from tkinter import messagebox

# env
from dotenv import load_dotenv
from os import getenv

# DEFINING CONSTS
TOTAL_AVAILABLE_COLORS = 8 # depends on the length of Colors
UI_SCALE:float = 1.0  # default scale. >1 scales up <1 scales down.
CODE_LENGTH:int = 4 # length of the code
COLOR_AMOUNT:int = 6 # default colors : between 4 and 8
MAX_TRIES:int = 12 # default tries : 12
def dotenv_loading():
    global UI_SCALE, CODE_LENGTH, COLOR_AMOUNT, MAX_TRIES
    load_dotenv()
    env_scale = getenv("SCALE")
    if env_scale:
        UI_SCALE = float(env_scale)
    env_length = getenv("LENGTH")
    if env_length:
        CODE_LENGTH = max(2, min(int(env_length), TOTAL_AVAILABLE_COLORS))
    env_colors = getenv("COLORS")
    if env_colors and int(env_colors) >= CODE_LENGTH:
        COLOR_AMOUNT = min(int(env_colors), TOTAL_AVAILABLE_COLORS)
    env_tries = getenv("TRIES")
    if env_tries:
        MAX_TRIES = max(int(env_tries), 1)
dotenv_loading()
def scaled(value: int) -> int:
    return max(1, round(value * UI_SCALE))

class Colors(Enum):
    BLACK = 0
    WHITE = 1
    RED = 2
    GREEN = 3
    BLUE = 4
    YELLOW = 5
    MAGENTA = 6
    ORANGE = 7
allowedColors: list[Colors] = list(Colors)[:COLOR_AMOUNT]
@dataclass
class Response:
    correct:int # amount of good color, good place
    placement:int # amount of good color, wrong placement
bgColor = "#C4C4C4"

# setup window
window = tk.Tk()
window.title("Mastermind")
window.resizable(False, False)
window.tk.call("tk", "scaling", float(window.tk.call("tk", "scaling")) * UI_SCALE)

# ASSETS
folder = "resources/"
def f(resource:str):
    return folder + resource

def make_photo(resource: str, base_subsample: int):
    ratio = Fraction(UI_SCALE / base_subsample).limit_denominator(16)
    return tk.PhotoImage(file=f(resource)).zoom(
        ratio.numerator, ratio.numerator
    ).subsample(ratio.denominator, ratio.denominator)

blackPawn = make_photo("blackPawn.png", 2)
whitePawn = make_photo("whitePawn.png", 2)
redPawn = make_photo("redPawn.png", 2)
greenPawn = make_photo("greenPawn.png", 2)
bluePawn = make_photo("bluePawn.png", 2)
yellowPawn = make_photo("yellowPawn.png", 2)
magentaPawn = make_photo("magentaPawn.png", 2)
orangePawn = make_photo("orangePawn.png", 2)
colorLinked:list[tk.PhotoImage] = [blackPawn, whitePawn, redPawn, greenPawn, bluePawn, yellowPawn, magentaPawn, orangePawn][:COLOR_AMOUNT]

blackDot = make_photo("blackPawn.png", 4)
whiteDot = make_photo("whitePawn.png", 4)

grayedPawn = make_photo("grayedPawn.png", 2)
grayedDot = make_photo("grayedPawn.png", 4)

# GAME DATA
correctCode: list[Colors] = random.sample(allowedColors, CODE_LENGTH) # the colors of the right code
correctCodeNodes: list[tk.Label | None] = [None] *CODE_LENGTH # the elements of the code : change them once game finish to reveal

currentInput: list[Colors | None] = [None] *CODE_LENGTH # current colors inputted or None if not inputted
inputNodes: list[tk.Button | None] = [None] *CODE_LENGTH # nodes of the input - change when user changes it

previousInputs: list[list[Colors | None] | None] = [None] *MAX_TRIES # filled with lists of the colors
previousNodes: list[list[tk.Label | None] | None] = [None] *MAX_TRIES # stores the actual nodes to update when the color changes
previousResponses: list[Response | None] = [None] *MAX_TRIES # stores the response for the guesses
previousResponsesNodes: list[list[tk.Label | None] | None] = [None] *MAX_TRIES # stores the actual nodes to display response
used_tries:int = 0

submitButton: tk.Button | None

### SETUP WINDOW ###
# setup main container
main = tk.Frame(window, bg=bgColor)
main.pack(fill="both", expand=True)

### DEF RUNTIMES ###
def lock():
    for button in inputNodes:
        assert button is not None
        button.config(state=tk.DISABLED)
    assert submitButton is not None
    submitButton.config(state=tk.DISABLED)
def free():
    for button in inputNodes:
        assert button is not None
        button.config(state=tk.NORMAL)
    assert submitButton is not None
    submitButton.config(state=tk.NORMAL)
def calculate_response():
    good = 0
    wrong = 0
    for colorIndex in range(CODE_LENGTH):
        if currentInput[colorIndex] == correctCode[colorIndex]:
            good += 1
        else:
            if currentInput[colorIndex] in correctCode:
                wrong += 1
    return Response(good, wrong)
def change_color(dialog:tk.Toplevel, which:int, color:Colors):
    if color in currentInput:
        to_reset = currentInput.index(color)
        currentInput[to_reset] = None
        node_to_reset = inputNodes[to_reset]
        assert node_to_reset is not None
        node_to_reset.config(image=grayedPawn)
    currentInput[which] = color
    button = inputNodes[which]
    assert button is not None
    button.config(image=colorLinked[color.value])
    dialog.destroy()
def color_dialog(which:int):
    # def dialog
    dialog = tk.Toplevel(window, bg=bgColor)
    dialog.title("Change color")
    dialog.transient(window)
    tk.Label(dialog, text="New color:", bg=bgColor).pack(pady=(0, scaled(5)), padx=(scaled(100), scaled(100)))
    # def buttons
    for color in allowedColors:
        btn = tk.Button(dialog, image=colorLinked[color.value], bg=bgColor, command=lambda fcolor=color: change_color(dialog, which, fcolor))
        if color == currentInput[which]:
            btn.config(state=tk.DISABLED)
        btn.pack()
    def on_destroy(event):
        if event.widget == dialog:
            free()
    dialog.bind("<Destroy>", on_destroy)
    lock()
def reveal():
    lock()
    for i in range(CODE_LENGTH):
        correctCodeNodes[i].config(image=colorLinked[correctCode[i].value])
def submit():
    # Assert input is correct
    if None in currentInput:
        messagebox.showerror("Invalid code", "Please fill the four buttons !", parent=window)
        return
    # display try
    global used_tries
    previousInputs[used_tries] = currentInput
    try_nodes = previousNodes[used_tries]
    assert try_nodes is not None
    for nodeIndex in range(CODE_LENGTH):
        try_node = try_nodes[nodeIndex]
        color = currentInput[nodeIndex]
        assert try_node is not None and color is not None
        try_node.config(image=colorLinked[color.value])
    # display computer response
    response = calculate_response()
    previousResponses[used_tries] = response
    try_answer_nodes = previousResponsesNodes[used_tries]
    assert try_answer_nodes is not None
    for i in range(response.correct):
        node = try_answer_nodes[i]
        assert node is not None
        node.config(image=whiteDot)
    for i in range(response.placement):
        node = try_answer_nodes[i + response.correct]
        assert node is not None
        node.config(image=blackDot)
    # increment try
    used_tries += 1
    # check if correct combination
    if currentInput == correctCode: # check winning: correct code
        reveal()
        messagebox.showinfo("Game finished", "You found he code and won !")
        return # make sure we don't "loose" if we won on the 12th try
    if used_tries == MAX_TRIES: # check loss: all attempts used
        reveal()
        messagebox.showinfo("Game finished", "You did not find the code...")

# mk title
title = tk.Label(main, text="Mastermind", font=("Arial", 50), bg=bgColor)
title.pack(pady=(0, scaled(20))) # padding 20px under

# container for the correct code
tk.Label(main, text="Correct code: ", bg=bgColor).pack()
correctCodeContainer = tk.Frame(main, bg=bgColor)
correctCodeContainer.pack(pady=(0, scaled(40))) # separate from tries
for i in range(CODE_LENGTH): # CREATE correct code nodes
    node = tk.Label(correctCodeContainer, image=grayedPawn, bg=bgColor)
    node.pack(side="left")
    correctCodeNodes[i] = node # add to list to be able to update

for i in range(MAX_TRIES): # fill null previous inputs and previous try nodes
    container = tk.Frame(main, bg=bgColor) # mk inner container - then voided
    container.pack(pady=(0, scaled(7)))
    containerList: list[tk.Label | None] = [None] *CODE_LENGTH # stores the colors to be able to update
    for y in range(CODE_LENGTH): # Create individuals color nodes
        node = tk.Label(container, image=grayedPawn, bg=bgColor)
        node.pack(side="left")
        containerList[y] = node # store to container list
    previousNodes[i] = containerList # store container list in main list
    # add computer response dots
    responseGrid = tk.Frame(container, bg=bgColor) # mk sub-inner container : in 'container', right to the main color dots
    responseGrid.pack(padx=(scaled(5), 0))
    responsesList: list[tk.Label | None] = [None] * CODE_LENGTH
    # create the grid
    mainIndex = 0
    for l in range(2): # lines
        column_range:int = math.floor(CODE_LENGTH /2) # first take /2 rounded : 4 > 2 and 11 > 5
        if l == 0 and CODE_LENGTH % 2 != 0: # if the first round AND we are impair : +1 (meaning 4 still 2 but 11 will be 6) - second line gets floored
            column_range +=1
        for c in range(column_range): # columns
            node = tk.Label(responseGrid, image=grayedDot, bg=bgColor)
            node.grid(row=l, column=c)
            responsesList[mainIndex] = node
            mainIndex += 1
    previousResponsesNodes[i] = responsesList

# input panel
tk.Label(main, text="Guess (click): ", bg=bgColor).pack()
inputContainer = tk.Frame(main, bg=bgColor)
inputContainer.pack(pady=(scaled(5), 0))
for i in range(CODE_LENGTH): # input nodes
    node = tk.Button(inputContainer, image=grayedPawn, bg=bgColor, command=lambda fi=i: color_dialog(fi))
    node.pack(side="left")
    inputNodes[i] = node

submitButton = tk.Button(main, text="Submit", bg=bgColor, command=lambda: submit())
assert submitButton is not None
submitButton.pack(pady=(scaled(5), 0))

### RUN GAME ###
window.mainloop()
