from Generator import GenerateGrid
import tkinter as tk
import numpy as np
import tkinter.messagebox as tmb

def isComplete(grid):
    global solvedGameGrid
    # Return True if the provided grid matches the solved (completed) grid
    return np.array(grid).astype(str).tolist() == solvedGameGrid
    
def createGrid(grid, disabled=False):
    for row in range(obj.m):
        for column in range(obj.n):
            but = tk.Button(root, text=grid[row][column], width=buttonSize, height=6, background="#434343" if not disabled else "#104539", fg="white", font="verdana 13", command=lambda i=row, j=column: swapBox((i, j)))
            but.place(x=gapx*column+initialx, y=gapy*row+initialy)
    
def swapBox(loc):
    global gameGrid, obj, moves
    x, y = loc
    if not gameGrid[x][y]:
        return
    elif not ( (y+1<obj.n and not gameGrid[x][y+1]) or (y-1>=0 and not gameGrid[x][y-1]) or (x+1<obj.m and not gameGrid[x+1][y]) or (x-1>=0 and not gameGrid[x-1][y]) ):
        return
    if y+1<obj.n and not gameGrid[x][y+1]:
        gameGrid[x][y], gameGrid[x][y+1] = gameGrid[x][y+1], gameGrid[x][y]
        createGrid(gameGrid)
    elif y-1>=0 and not gameGrid[x][y-1]:
        gameGrid[x][y], gameGrid[x][y-1] = gameGrid[x][y-1], gameGrid[x][y]
        createGrid(gameGrid)
    elif x+1<obj.m and not gameGrid[x+1][y]:
        gameGrid[x][y], gameGrid[x+1][y] = gameGrid[x+1][y], gameGrid[x][y]
        createGrid(gameGrid)
    elif x-1>=0 and not gameGrid[x-1][y]:
        gameGrid[x][y], gameGrid[x-1][y] = gameGrid[x-1][y], gameGrid[x][y]
        createGrid(gameGrid)
    moves.set(moves.get()+1)
    moves_label.config(text=f"Moves: {moves.get()}")
    if isComplete(gameGrid):
        print("GAME COMPLETED!")
        tmb.showinfo("Congratulations!", f"You have completed the puzzle in {moves.get()}!")
        createGrid(gameGrid, disabled=True)
        

root = tk.Tk()
root.geometry("700x500")
root.state('zoomed')
root.title("SLIDING PUZZLE")
obj = GenerateGrid()

moves = tk.IntVar(value=0)

buttonSize = 15
gapx = 170
gapy = 135
initialx = 200
initialy = 200
gameGrid = obj.create()
solvedGameGrid = obj.solvedGrid()
print(solvedGameGrid)
print(gameGrid)
createGrid(gameGrid)

moves_label = tk.Label(root, text=f"Moves: {moves.get()}", font="verdana 30")
moves_label.place(x=200, y=100)

root.mainloop()
