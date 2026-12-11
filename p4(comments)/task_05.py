try:
    with open('input.txt', 'r', encoding='utf-8') as source:
        values = source.read().split()
    a, b, c = map(int, values)
    result = str(a / b + c)
except ValueError:
    result = 'data error'
except ZeroDivisionError:
    result = 'division by 0'
with open('output.txt', 'w', encoding='utf-8') as target:
    target.write(result)
