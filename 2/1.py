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

