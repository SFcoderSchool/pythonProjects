# Lights Out
# turn off every light on the grid, but pressing a light also flips the ones touching it

# Steps
# - import random and set SIZE to 5 so the grid size is easy to change

# - make a function that builds an empty board of lights that are all off (0) and gives it back
# - write a show function so you can see the board on the screen
# - flip a single light from off to on, or on to off, without going off the edge of the board

# - make pressing a light flip itself and the 4 lights touching it
# - check the whole board to see if every light is off, and give back True or False

# - scramble the board by pressing random lights so the puzzle can always be solved
# - scramble again if the board happens to start already solved

# - show the instructions and start the game loop
# - ask the player for a row and column, or "q" to quit
# - check the move is two numbers on the board, then press that light and count the move
# - check if the player won after every move

# - when the loop ends, print a win message or a thanks for playing message with the move count

# Bonus
# - add a hint function that finds the first light that is on and prints its row and column
# - let the player type "new" to scramble a fresh board and reset the move counter

import random

SIZE = 5


def make_board():
  board = []
  for i in range(SIZE):
    row = []
    board.append(row)
    for j in range(SIZE):
      row.append(0)
  return board


def flip(board, r, c):
  # Only flip the light if it is actually on the board
  if r >= 0 and r < SIZE and c >= 0 and c < SIZE:
    if board[r][c] == 0:
      board[r][c] = 1
    else:
      board[r][c] = 0


def press(board, row, col):
  # Pressing a light flips it and the 4 lights touching it
  flip(board, row, col)
  flip(board, row - 1, col)
  flip(board, row + 1, col)
  flip(board, row, col - 1)
  flip(board, row, col + 1)


def won(board):
  for i in range(len(board)):
    for j in range(len(board[i])):
      if board[i][j] == 1:
        return False
  return True


def scramble(board):
  # Start from a solved board and press random lights,
  # so the puzzle can always be solved
  for i in range(10):
    row = random.randrange(SIZE)
    col = random.randrange(SIZE)
    press(board, row, col)


def show(board):
  header = "  "
  for i in range(SIZE):
    header = header + str(i) + " "
  print("")
  print(header)

  for i in range(SIZE):
    line = str(i) + " "
    for j in range(SIZE):
      if board[i][j] == 1:
        line = line + "O "
      else:
        line = line + ". "
    print(line)


board = make_board()
scramble(board)
while won(board):
  # Rare case: the random presses cancelled out, so try again
  scramble(board)

moves = 0
playing = True

print("LIGHTS OUT: turn off every light (O).")
print("Type a row and column like '2 3', or 'q' to quit.")

while playing and not won(board):
  show(board)
  text = input("Your move: ")
  text = text.strip().lower()

  if text == "q":
    playing = False
  else:
    parts = text.split()
    if len(parts) == 2 and parts[0].isdigit() and parts[1].isdigit():
      row = int(parts[0]) 
      col = int(parts[1]) 
      if row >= 0 and row < SIZE and col >= 0 and col < SIZE:
        press(board, row, col)
        moves = moves + 1
      else:
        print("Numbers must be between 1 and " + str(SIZE))
    else:
      print("Please type two numbers, like: 2 3")

if won(board):
  show(board)
  print("You won in " + str(moves) + " moves!")
else:
  print("Thanks for playing! You made " + str(moves) + " moves.")