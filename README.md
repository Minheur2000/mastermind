# MasterMind

## Rules
The game has two players. The first one chooses a 6-long color code with 10 different colors possible. The players should first decide if using two times the same color in the code is allowed (harder).

The guesser should now try a code with the colors he has. Then, the other player tells him how many correctly placed colors and how many incorrectly placed colors there are. Finally, the guesser takes another turn. The guesser has 20 turns to find the code and win, else he loses.

## How the program does it
You play against a computer : you are the guesser. The computer won't use two times the same color. You select which spot you want to change, then the color you want it to have. Then, you press the submit button and the computer responds with how many correctly placed / incorrectly placed / wrong colors you have.

## What you have on screen
You first have the title, then the game's content :
* All away up, the hidden code the computer chose
* The 20th try
* The 19th try
* ...
* The 1st try
* Your actual input plus the submit button
* The buttons to choose which input you are changing
* The buttons to choose which color to change to

Right of the tries are the computer's response for this try. It is 6 dots that can be white (x whites means x correctly placed), black (x blacks means x incorrectly placed) or empty (x empty means x wrong).
