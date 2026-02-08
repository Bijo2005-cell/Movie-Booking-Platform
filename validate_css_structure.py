
import re

file_path = r"d:\Main Project\Movie_Booking\templates\home.html"

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Find style block
start_tag = "<style>"
end_tag = "</style>"
start_pos = content.find(start_tag)
end_pos = content.find(end_tag, start_pos)

if start_pos == -1 or end_pos == -1:
    print("Could not find style block")
    exit()

css_body = content[start_pos + len(start_tag):end_pos]
# We also include the text BEFORE the style block to use line numbers correctly if needed, 
# but for balance check, just the body is enough.

print(f"Checking CSS block of length {len(css_body)}")

state = "NORMAL"
brace_balance = 0
i = 0
length = len(css_body)

while i < length:
    char = css_body[i]
    
    if state == "NORMAL":
        if char == '{':
            brace_balance += 1
        elif char == '}':
            brace_balance -= 1
        elif char == '/' and i + 1 < length and css_body[i+1] == '*':
            state = "COMMENT"
            i += 1
        elif char == '"':
            state = "STRING_DOUBLE"
        elif char == "'":
            state = "STRING_SINGLE"
            
    elif state == "COMMENT":
        if char == '*' and i + 1 < length and css_body[i+1] == '/':
            state = "NORMAL"
            i += 1
            
    elif state == "STRING_DOUBLE":
        if char == '"' and css_body[i-1] != '\\': # Simple escape check
             state = "NORMAL"
             
    elif state == "STRING_SINGLE":
        if char == "'" and css_body[i-1] != '\\':
             state = "NORMAL"
    
    # Check for negative balance
    if brace_balance < 0 and state == "NORMAL":
        print(f"Fatal: Negative brace balance at offset {i}. Context: {css_body[max(0, i-20):i+20]}")
        break

    i += 1

print(f"Final brace balance: {brace_balance}")
if brace_balance != 0:
    print("Mismatch detected!")
else:
    print("Structure looks valid.")
