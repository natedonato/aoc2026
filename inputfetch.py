import sys
import requests

day = int(sys.argv[1])

if day < 1 or day > 12:
    raise ValueError("Bad input")

with open("session_token.txt", "r", encoding="utf-8") as file:
    session_token = file.read()


url = f"https://adventofcode.com/2026/day/{day}/input"

print(url)
headers = {"cookie": f"session={session_token}"}


response = requests.get(url, headers=headers)

input_text = response.text

print(input_text)

with open(f"{day}/input.txt", "w", encoding="utf-8") as file:
    file.write(input_text)

print("\nDone")