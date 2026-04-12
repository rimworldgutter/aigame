filepath = 'index.html'
positions = [95193]

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

for pos in positions:
    line = content.count('\n', 0, pos) + 1
    col = pos - content.rfind('\n', 0, pos)
    start = max(0, pos - 50)
    end = min(len(content), pos + 100)
    snippet = content[start:end].replace('\n', '\\n')
    print(f"Position {pos}: Line {line}, Col {col}")
    print(f"Snippet: {snippet}")
