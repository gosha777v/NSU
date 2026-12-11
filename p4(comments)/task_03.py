word = ''
with open('input.txt', 'r', encoding='utf-8') as source:
    for line in source:
        line = line.rstrip('\r\n')
        if line:
            word += line[0]
with open('output.txt', 'w', encoding='utf-8') as target:
    target.write(word)
