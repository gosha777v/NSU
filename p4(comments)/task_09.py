import os
os.makedirs('simple', exist_ok=True)
with open('input.txt', 'r', encoding='utf-8') as source:
    lines = source.readlines()
path = os.path.join('simple', 'output.txt')
with open(path, 'w', encoding='utf-8') as target:
    for i in range(1, len(lines), 2):
        target.write(lines[i])
