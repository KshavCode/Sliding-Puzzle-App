from random import randint
class GenerateGrid:
    def __init__(self, m=3, n=3):
        self.m = m
        self.n = n
        self.grid = [[0 for _ in range(n)] for _ in range(m)]

    def create(self):
        self.grid[randint(0, self.m-1)][randint(0, self.n-1)] = ""
        currentNum = 1
        while currentNum!=self.m*self.n:
            locx, locy = randint(0, self.m-1), randint(0, self.n-1)
            if self.grid[locx][locy] != 0:
                continue
            self.grid[locx][locy] = str(currentNum)
            currentNum += 1
        return self.grid
    
    def solvedGrid(self):
        currentNum = 1
        actualGrid = []
        for _ in range(self.m):
            row = []
            for _ in range(self.n):
                if currentNum == self.m * self.n:
                    row.append("")
                else:
                    row.append(str(currentNum))
                    currentNum += 1
            actualGrid.append(row)
        return actualGrid
            
        
if __name__ == "__main__" :
    obj = GenerateGrid()
    print(obj.solvedGrid())