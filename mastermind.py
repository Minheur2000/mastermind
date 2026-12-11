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

# ASSETS
folder = "resources/"
blackPawn = "blackPawn.png"
whitePawn = "whitePawn.png"
redPawn = "redPawn.png"
greenPawn = "greenPawn.png"
bluePawn = "bluePawn.png"
yellowPawn = "yellowPawn.png"

blackDot = "blackDot.png"
whiteDot = "whiteDot.png"

# GAME DATA
correctCode = [None, None, None, None]
currentInput = [None, None, None, None]
previousInputs = [] # filled with 12 null lists. they'll be filled when the
for i in range(0, 12):
    previousInputs.append(None)
