month_days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
with open('input.txt', 'r', encoding='utf-8') as source:
    lines = source.readlines()
today_day, today_month = map(int, lines[0].strip().split('.'))
today_number = sum(month_days[:today_month - 1]) + today_day
n = int(lines[1].strip())
with open('output.txt', 'w', encoding='utf-8') as target:
    for i in range(n):
        cell, date_text = lines[i + 2].split()
        day, month = map(int, date_text.split('.'))
        stored_number = sum(month_days[:month - 1]) + day
        if today_number - stored_number > 3:
            target.write(cell + '\n')
