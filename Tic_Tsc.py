import numpy as np
board = np.zeros((3,3),dtype=int)

def print_board(b):
    symbols = {0:" ", 1: "X",-1 : "O" }
    for r in range(3):
        row = " | ".join(symbols[var] for var in b[r])
        print(" "+row)
        if r<2:
            print("---+----+---")
    print()

def check_winner(b):
    if 3 in np.sum(b,axis =1) or 3 in np.sum(b,axis = 0):
        return "X"
    if -3 in np.sum(b,axis =1) or -3 in np.sum(b,axis = 0):
        return "O"
    if np.trace(b)==3 or np.trace(np.fliplr(b))==3:
        return "X"
    if np.trace(b)==-3 or np.trace(np.fliplr(b)) ==-1:
        return "O"
    if not 0 in b:
        return "DRAW"
    return None
current = 1
while True:
    if current == 1:
        player = "X"
    else:
        player = "O"
    try:
        row = int(input(player +"- Enter Row (0,1,2): \n"))
        column = int(input(player +"- Enter Column (0,1,2): \n"))
    except ValueError:
        print("Please enter numbers only \n")
        continue
    if row<0 or row>2 or column<0 or column>2:
        print("Row and Column must be between 0 and 2. \n")
    
    if board[row,column] !=0:
        print("cell already taken.")
        continue
        
    board[row,column] = current
    print_board(board)
    result = check_winner(board)
    if result!=None:
        if result =="DRAW":
            print("It's a draw!")
        else:
            print(result +" wins!!")
            break
    if current ==1:
        current = -1
    else:
        current = 1
