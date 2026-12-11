with open('input.txt', 'r', encoding='utf-8') as source:
    text = source.read()
result = text.upper()
with open('output.txt', 'w', encoding='utf-8') as target:
    target.write(result)
