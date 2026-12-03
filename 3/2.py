import sys
import collections

# parse inputs

test = False

if len(sys.argv) > 1 and sys.argv[1] == "-t":
    test = True

input_file = "input.txt" if test == False else "sample.txt" 

with open(input_file, "r", encoding="utf-8") as file:
    lines = file.read()

lines = lines[:-1]
lines = lines.split("\n")

# start work

num_rows = len(lines)
num_cols = len(lines[0])

treemap = {}

for r in range(num_rows):
    treemap[r] = {}
    for c in range(num_cols):
        if lines[r][c] == "#":
            treemap[r][c] = True
        else:
            treemap[r][c] = False

def countSquares(r,c):
    squares = 0

    for i in range(1,num_rows - r):
        for offset in range(0, i):
            if c + offset >= num_cols or treemap[r][c + offset] != True:
                continue
            
            isSquare = True
            coords = [(r, c + offset)]
            
            if c + i >= num_cols:
                break
            
            coords.append((r + offset, c+i))
            coords.append((r + i - offset, c))
            coords.append((r + i , c + i - offset ))

            for (row,col) in coords:
                if treemap[row][col] != True:
                    isSquare = False
                    break

            if isSquare:
                squares += 1

    return squares

total_squares = 0

for r in range(num_rows):
    for c in range(num_cols):
        total_squares += countSquares(r,c)

print("total squares", total_squares)