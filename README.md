# Minesweeper Game

A classic Minesweeper game implemented in Python using Tkinter.

## Requirements

- Python 3.x
- Tkinter (usually comes with Python installation)

## How to Run

1. Make sure you have Python installed on your system
2. Run the game using:
   ```
   python minesweeper.py
   ```

## How to Play

1. **Starting the Game**:
   - The game starts with a 9x9 grid
   - Your first click is always safe
   - There are 10 mines hidden in the grid

2. **Game Controls**:
   - Left-click to reveal a cell
   - Right-click to place/remove a flag (🚩)
   - Use the Game menu to start a new game or exit

3. **Game Rules**:
   - Numbers show how many mines are adjacent to that cell
   - Empty cells (no adjacent mines) will automatically reveal surrounding cells
   - Avoid clicking on mines (💣)
   - Flag all mines to win the game

4. **Winning the Game**:
   - You win when all non-mine cells are revealed
   - All mines must be correctly flagged

5. **Game Over**:
   - The game ends if you click on a mine
   - All mines will be revealed when you lose

## Features

- Clean and intuitive interface
- First-click safety
- Automatic cell revealing
- Mine flagging system
- Win/lose detection
- New game option
- Built-in instructions

Enjoy playing! 