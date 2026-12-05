# Number Grid
# move around a grid of shuffled numbers, collecting points, until there are no moves left

# Steps
# Part 1: build the whole game for Player 1 only
# - import random
# - make a function that builds the grid: a list of 1 to 15, shuffled, with -1 added at the front to mark the player
# - split that list into 4 rows of 4 to make a 2d list
# - make a function that prints the grid so the numbers line up neatly

# - make Player 1 variables: row, column, grid, and score
# - make a function that finds which moves are allowed: up, down, left, or right, staying on the grid and not stepping on a 0
# - start the game loop and show Player 1 their score, their grid, and their move choices
# - ask Player 1 for a move

# - set the spot Player 1 is leaving to 0 so it cannot be used again
# - change the row or column based on the move they typed
# - add the number on the new spot to the score, then mark the new spot with -1
# - test Player 1 on their own until it works

# - add the diagonal moves as an extra challenge
# - stop the loop when Player 1 has no moves left, then print the final score and grid

# Part 2: now that Player 1 works, add Player 2
# - make Player 2 variables with their own separate grid
# - copy the Player 1 turn and change it to use the Player 2 variables
# - change the stop rule so the game only ends when both players have no moves left
# - print the final score and grid for both players

import random

def roll_dice():
  return random.randint(1,10)

def gen_grid():
  nums = []
  for i in range(1,16):
    nums.append(i)
  random.shuffle(nums)
  nums.insert(0,-1)

  grid=[]
  for i in range(len(nums)):
    if i % 4 == 0:
      row = []
      grid.append(row)
    row.append(nums[i])

  return grid

def output_grid(grid):
  display = ""
  for i in range(len(grid)):
    for j in range(len(grid[i])):
      if grid[i][j] >= 10 or grid[i][j] == -1:
        display = display + str(grid[i][j]) + " "
      else:
        display = display + str(grid[i][j]) + "  "
    display = display + '\n'
  print(display)

def find_moves(grid, r, c):
  options = []
  if r - 1 > -1 and grid[r-1][c] != 0:
    options.append('up')
  if r + 1 < 4 and grid[r+1][c] != 0:
    options.append('down')
  if c - 1 > -1 and grid[r][c-1] != 0:
    options.append('left')
  if c + 1 < 4 and grid[r][c+1] != 0:
    options.append('right')

  # optional if time
  if r - 1 > -1 and c - 1 > -1 and grid[r-1][c-1] != 0:
    options.append('upleft')
  if r + 1 < 4 and c - 1 > -1 and grid[r+1][c-1] != 0:
    options.append('downleft')
  if r + 1 < 4 and c + 1 < 4 and grid[r+1][c+1] != 0:
    options.append('downright')
  if r - 1 > -1 and c + 1 < 4 and grid[r-1][c+1] != 0:
    options.append('upright')

  return options

p1row = 0
p1col = 0
p1grid = gen_grid()
p1score = 0

p2row = 0
p2col = 0
p2grid = gen_grid()
p2score = 0

while True:
  print('player 1 turn!')
  print('current score:', p1score)
  output_grid(p1grid)
  moves = find_moves(p1grid, p1row, p1col)
  print('pick a move', moves)
  p1 = input()

  p1grid[p1row][p1col] = 0
  if p1 == 'up':
    p1row = p1row - 1
  if p1 == 'down':
    p1row = p1row + 1
  if p1 == 'left':
    p1col = p1col - 1
  if p1 == 'right':
    p1col = p1col + 1

  # optional if time
  if p1 == 'upleft':
    p1row -= 1
    p1col -= 1
  if p1 == 'downleft':
    p1row += 1
    p1col -= 1
  if p1 == 'downright':
    p1row += 1
    p1col += 1
  if p1 == 'upright':
    p1row -= 1
    p1col += 1

  p1score = p1score + p1grid[p1row][p1col]
  p1grid[p1row][p1col] = -1

  print('player 2 turn!')
  print('current score:', p2score)
  output_grid(p2grid)
  moves = find_moves(p2grid, p2row, p2col)
  print('pick a move', moves)
  p2 = input()

  p2grid[p2row][p2col] = 0
  if p2 == 'up':
    p2row = p2row - 1
  if p2 == 'down':
    p2row = p2row + 1
  if p2 == 'left':
    p2col = p2col - 1
  if p2 == 'right':
    p2col = p2col + 1

  # optional if time
  if p2 == 'upleft':
    p2row -= 1
    p2col -= 1
  if p2 == 'downleft':
    p2row += 1
    p2col -= 1
  if p2 == 'downright':
    p2row += 1
    p2col += 1
  if p2 == 'upright':
    p2row -= 1
    p2col += 1

  p2score = p2score + p2grid[p2row][p2col]
  p2grid[p2row][p2col] = -1

  if find_moves(p1grid, p1row, p1col) == [] and find_moves(p2grid, p2row, p2col) == []: 
    break





print('p1 final score', p1score)
output_grid(p1grid)

print('p2 final score', p2score)
output_grid(p2grid)