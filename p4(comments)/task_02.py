with open('input.txt', 'r', encoding='utf-8') as source:
    lines = source.readlines()
with open('output.txt', 'w', encoding='utf-8') as target:
    for line in lines:
        if line.startswith(('A', 'a')):
            target.write(line)
