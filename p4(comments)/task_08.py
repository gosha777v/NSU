steps = []
with open('input.txt', 'r', encoding='utf-8') as source:
    for line in source:
        steps.append(int(line.strip()))
month_days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
start = 0
with open('output.txt', 'w', encoding='utf-8') as target:
    for count in month_days:
        month_steps = steps[start:start + count]
        average = sum(month_steps) / count
        target.write(str(average) + '\n')
        start += count
