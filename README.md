# MasterMind
*[Jump to Quick setup](#quick-setup)*

## Rules
The game has two players. The first one chooses a 4-long color code with 6 different colors possible. The players should first decide if using two times the same color in the code is allowed (harder).

The guesser should now try a code with the colors he has. Then, the other player tells him how many correctly placed colors and how many incorrectly placed colors there are by giving him pins : a white pin means a correctly placed pawn, and a black one means a correct color but incorrect placement. Finally, the guesser takes another turn. The guesser has 12 turns to find the code and win, else he loses.

## How the program does it
You play against a computer : you are the guesser. The computer won't use two times the same color. You select which spot you want to change, then the color you want it to have. Then, you press the submit button and the computer responds with four pins: white, black or gray (respectively: correct, wrong placement, and wrong).

## What changes ?
This game gives you control about how you play the game. Thanks to the `.env` file (see [here](#config--customization)).
You can customize :
* The amount of tries you have
* The length of the code
* The amount of colors you have

## Play the game
### What you have on screen
* Title
* Correct code (hidden)
* Your tries :
  * Aligned from the left, the color pawns
  * To the right, the answer of the computer
* Your actual input (clickable pawns to change the colors)
* The submit button

### Important points
* The code won't contain two times the same color.
* If you select a color already in your input, the corresponding pawn will change to gray
* Gray mean "nothing" or "unaffected"
* In the response :
  * A white dot means there is a **correctly placed** pawn
  * A black dot means there's a color that **is** in the code, but **not in the right place**
  * A brown dot means there's a color **not** in the code.

### How to play
1. Start the game
2. The computer automatically chooses a code
3. Start guessing : click the pawns to change their colors
4. Click the submit button to actually try
5. Read the answer given by the computer
6. Try again !

## Quick setup
How to run the app ?

> You will need to already know theses :
> * Git installed
> * Access to the terminal (linux) or, on Windows, PowerShell / the command line
> * Python3 (correctly) installed
> 
> Plus, we assume you know a minimum how to use a terminal.

### Copy the repo
```bash
git clone --branch <version> --single-branch https://github.com/Minheur2000/mastermind.git
cd mastermind
```
Replace `<version>` with the lastest tag (currently : `1.1`)

You will arrive in the app's folder.
### Creating the `.venv`
```bash
python -m venv .venv
```
And activate (enter) it:
```bash
# Linux
source .venv/bin/activate
```
```powershell
# PowerShell (Windows)
.venv\Scripts\Activate.psl
```
```cmd
REM cmd (command line, Windows)
.venv\Scripts\activate.bat
```
If you leave the venv, you will need to re-activate it. Once activate, your terminal should display something like this (the `(.venv)` is important here):<br>
![](resources/terminal-venv.png)<br>
It means you have *activated* the venv and that you can continue. You will have to re-activate it each time (or use an IDE doing it for you).

### Installing dependencies
Load the dependencies file:
```bash
pip install -r requirements.txt
```
You will also need to have Tkinter installed. On Windows, it should ship with python: once in your venv, you can check by using
```bash
python -m tkinter
```
If a demonstration window appears, it works. If it doesn't:
* Windows: repair your python installation
* Linux: it doesn't ship with python. Run the following command:
```bash
sudo dnf install python3-tkinter
```

### Run the app
Still in your venv, you should be able to run the `mastermind.py` file, and it should start the game:
```bash
python mastermind.py
```

### Config & customization
The app risk to be too small or too big tho. You might also want other customization. You can use the `.env` to change this, copy the file
```bash
# Linux
cp .env.default .env
```
```powershell
# PowerShell
Copy-Item .env.default .env
```
```cmd
REM cmd
copy .env.default .env
```
Then open the `.env` file in your text editor. You can see the example `.env` file [here](.env.default).
From now the documentation directly in the file should be self-explanatory.
