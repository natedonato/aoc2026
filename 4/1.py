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

total_instructions = 0

for line in lines:
    min_instruction_length = 1
    solved = False

    while solved == False:
        solved = True
        instructions = ["?"] * min_instruction_length

        for idx, curr_color in enumerate(line):
            curr_instruction = instructions[idx % min_instruction_length]
            if curr_instruction != curr_color and curr_color != "?":
                if curr_instruction == "?":
                    instructions[idx % min_instruction_length] = curr_color
                else:
                    solved = False
                    break
        if solved == False:
            min_instruction_length += 1

    total_instructions += min_instruction_length

print("total", total_instructions)