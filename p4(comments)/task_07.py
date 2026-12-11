with open('input.txt', 'r', encoding='utf-8') as source:
    lines = source.readlines()
with open('input.txt', 'w', encoding='utf-8') as target:
    for line in lines:
        if line.strip() != '100':
            target.write(line)
