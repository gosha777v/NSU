import os

os.makedirs('simple', exist_ok=True)

with open('input.txt') as infile:
    lines = infile.readlines()

with open(os.path.join('simple', 'output.txt'), 'w') as outfile:
    for i in range(1, len(lines), 2):
        outfile.write(lines[i])
