import os

def check_braces(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    open_braces = 0
    close_braces = 0
    stack = []
    
    for i, char in enumerate(content):
        if char == '{':
            open_braces += 1
            stack.append(i)
        elif char == '}':
            close_braces += 1
            if stack:
                stack.pop()
            else:
                print(f"Unmatched closing brace at character {i}")
    
    print(f"Total opening braces: {open_braces}")
    print(f"Total closing braces: {close_braces}")
    
    if stack:
        print(f"Unmatched opening braces at positions: {stack}")
        # Print context for the first unmatched brace
        first = stack[0]
        start = max(0, first - 50)
        end = min(len(content), first + 50)
        print(f"Context for first unmatched brace: ...{content[start:end]}...")
    else:
        print("All braces are matched.")

if __name__ == "__main__":
    check_braces('index.html')
