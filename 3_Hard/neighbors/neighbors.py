import random

def roll_dice():
  return random.randint(1,10)

def gen_grid():
  grid=[]
  for i in range(5):
    row = []
    grid.append(row)
    for j in range(5):
      row.append(0)

  return grid

def calculate_points(grid):
  score = 0

  # horizontal check 
  for i in range(len(grid)):
    for j in range(len(grid[i])):
      # accept the number only if there is a number next to it
      cur_num = grid[i][j]
      if j-1 > -1 and grid[i][j-1] == cur_num:
        score = score + cur_num
      elif j+1 < 5 and grid[i][j+1] == cur_num:
        score = score + cur_num
  
  print(score)
  # vertical check
  for i in range(len(grid)):
    for j in range(len(grid[i])):
      # accept the number only if there is a number next to it
      cur_num = grid[i][j]
      if i-1 > -1 and grid[i-1][j] == cur_num:
        score = score + cur_num
      elif i+1 < 5 and grid[i+1][j] == cur_num:
        score = score + cur_num

  return score

def output_grid(grid):
  display = ""
  for i in range(len(grid)):
    for j in range(len(grid[i])):
      if grid[i][j] == 10:
        display = display + str(grid[i][j]) + " "
      else:
        display = display + str(grid[i][j]) + "  "
    display = display + '\n'
  print(display)



p1grid = gen_grid()
p2grid = gen_grid()

for i in range(25):
  num = roll_dice()
  print('current number', num)

  print('player 1 turn')
  output_grid(p1grid)
  r = int(input('where to input r: '))
  c = int(input('where to input c: '))
  p1grid[r][c] = num

  print('player 2 turn')
  output_grid(p2grid)
  r = int(input('where to input r: '))
  c = int(input('where to input c: '))
  p2grid[r][c] = num



output_grid(p1grid)
print()
output_grid(p2grid)

p1score = calculate_points(p1grid)
p2score = calculate_points(p2grid)

print('p1 Score:', p1score)
print('p2 Score:', p2score)

if p1score > p2score:
  print('p1 wins')
elif p2score > p1score:
  print('p2 wins')
else:
  print('tie')