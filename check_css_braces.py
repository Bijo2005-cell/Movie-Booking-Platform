
import re

file_path = r"d:\Main Project\Movie_Booking\templates\home.html"

with open(file_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Style block roughly from index 16 (line 17) to index 488 (line 489)
# Let's find the exact indices
start_idx = -1
end_idx = -1

for i, line in enumerate(lines):
    if "<style>" in line:
        start_idx = i
    if "</style>" in line:
        end_idx = i
        break

print(f"Style block found from line {start_idx+1} to {end_idx+1}")

if start_idx == -1 or end_idx == -1:
    print("Could not find style block")
    exit()

css_content = "".join(lines[start_idx+1:end_idx])

# Remove comments
css_content = re.sub(r'/\*.*?\*/', '', css_content, flags=re.DOTALL)

open_braces = css_content.count('{')
close_braces = css_content.count('}')

print(f"Open braces: {open_braces}")
print(f"Close braces: {close_braces}")

if open_braces != close_braces:
    print("Brace mismatch!")
    # Find where it goes wrong
    balance = 0
    for i, char in enumerate(css_content):
        if char == '{':
            balance += 1
        elif char == '}':
            balance -= 1
        if balance < 0:
            print(f"Negative balance at char {i}")
            break
    if balance > 0:
        print(f"Positive balance {balance} at end")

else:
    print("Braces are balanced.")
