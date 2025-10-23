def solveSudoku(board):
def is_valid(num, row, col):
# Check row and column
for i in range(9):
if board[row][i] == num or board[i][col] == num:
return False
# Check 3x3 sub-grid
start_row, start_col = 3 * (row // 3), 3 * (col // 3)
for i in range(start_row, start_row + 3):
for j in range(start_col, start_col + 3):
if board[i][j] == num:
return False
return True

def backtrack():
for i in range(9):
for j in range(9):
if board[i][j] == '.':
for num in map(str, range(1, 10)):
if is_valid(num, i, j):
board[i][j] = num
if backtrack():
return True
board[i][j] = '.'
return False
return True

backtrack()
