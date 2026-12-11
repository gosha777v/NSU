with open('input.txt', 'r', encoding='utf-8') as source:
    with open('output.txt', 'w', encoding='utf-8') as target:
        for line in source:
            content = line.rstrip('\r\n')
            if len(content) > 20:
                target.write(line)
