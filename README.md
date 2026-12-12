# MasterMind
*[Jump to Quick setup](#quick-setup)*

## Rules
The game has two players. The first one chooses a 4-long color code with 6 different colors possible. The players should first decide if using two times the same color in the code is allowed (harder).

The guesser should now try a code with the colors he has. Then, the other player tells him how many correctly placed colors and how many incorrectly placed colors there are. Finally, the guesser takes another turn. The guesser has 12 turns to find the code and win, else he loses.

## How the program does it
You play against a computer : you are the guesser. The computer won't use two times the same color. You select which spot you want to change, then the color you want it to have. Then, you press the submit button and the computer responds with how many correctly placed / incorrectly placed / wrong colors you have.

## What you have on screen
You first have the title, then the game's content :
* All away up, the hidden code the computer chose
* The 12th try
* The 11th try
* ...
* The 1st try
* Your actual input plus the submit button
* The buttons to choose which input you are changing
* The buttons to choose which color to change to

Right of the tries are the computer's response for this try. It is 4 dots that can be white (x whites means x correctly placed), black (x blacks means x incorrectly placed) or empty (x empty means x wrong).

## Quick setup
How to run the app ?

> You will need to already know theses :
> * Git installed
> * Access to the terminal (linux) or, on Windows, PowerShell / the command line
> * Python3 (correctly) installed
> 
> Plus, we assume you know a minimum how to use a terminal.

First, copy the repo:
```bash
git clone https://github.com/Minheur2000/mastermind.git
cd mastermind
```
You will arrive in the app's folder. You will need to create the `.venv`:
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

Then, install the dependencies:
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

Now, the app is ready. Still in your venv, you should be able to run the `mastermind.py` file, and it should start the game:
```bash
python mastermind.py
```

The app risk to be too small or too big tho. You can use the `.env` to change this, copy the file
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
Then open the `.env` file in your text editor and change the `SCALE` value.
* <1 scales down
* \>1 scales up
You can Change it a bit, and you'll eventually find a good scale for your monitor.
