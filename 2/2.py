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

c = collections.Counter(colors)

#starts at red
c["r"] += 1

current_idx = 0
dist = 0

for color, count in c.items():
    dist += 6 * (count - 1)

current_color = "r"
l = len(c)

for i in range(l - 1):
    del(c[current_color])

    best_dist = 0
    best_next_idx = 0

    for next_idx, next_color in enumerate(points):
        if next_color not in c:
            continue 
        
        current_dist = 0
        
        if next_idx > current_idx:
            current_dist = next_idx - current_idx
        else:
            current_dist = next_idx + 6 - current_idx

        if current_dist > best_dist:
            best_dist = current_dist
            best_next_idx = next_idx
        

    dist += best_dist 
    current_idx = best_next_idx
    current_color = points[current_idx]

print("total dist", dist)
