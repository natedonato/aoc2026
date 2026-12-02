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
colors = lines[0]
print(colors)

points = "roygbiv"

current_idx = 0
dist = 0

for c in colors:
    print(c)
    next_idx = points.find(c)
    print(current_idx, next_idx)
    
    if next_idx > current_idx:
        dist += next_idx - current_idx
    else:
        dist += next_idx + 6 - current_idx

    print(dist)

    current_idx = next_idx

print("total dist", dist)
