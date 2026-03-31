grid = [
[5,3,0,0,7,0,0,0,0],
[6,0,0,1,9,5,0,0,0],
[0,9,8,0,0,0,0,6,0],
[8,0,0,0,6,0,0,0,3],
[4,0,0,8,0,3,0,0,1],
[7,0,0,0,2,0,0,0,6],
[0,6,0,0,0,0,2,8,0],
[0,0,0,4,1,9,0,0,5],
[0,0,0,0,8,0,0,7,9]
]

def is_valid(r,c,num):
    for i in range(9):
        if grid[r][i]==num or grid[i][c]==num:
            return False
    sr,sc = r-r%3, c-c%3
    for i in range(3):
        for j in range(3):
            if grid[sr+i][sc+j]==num:
                return False
    return True

def solve():
    for r in range(9):
        for c in range(9):
            if grid[r][c]==0:
                for num in range(1,10):
                    if is_valid(r,c,num):
                        grid[r][c]=num
                        if solve():
                            return True
                        grid[r][c]=0
                return False
    return True

solve()

for row in grid:
    print(row)

