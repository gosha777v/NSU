try:
    with open('input.txt', 'r', encoding='utf-8') as source:
        first_line = source.readline()
        n = int(first_line.strip())
        remaining_lines = source.readlines()
    if len(remaining_lines) == n:
        result = 'YES'
    else:
        result = 'NO'
except ValueError:
    result = 'ERROR'
with open('output.txt', 'w', encoding='utf-8') as target:
    target.write(result)
