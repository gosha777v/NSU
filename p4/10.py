days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

with open('input.txt') as infile:
    lines = infile.read().split()

today_d, today_m = map(int, lines[0].split('.'))
today = sum(days[:today_m - 1]) + today_d

n = int(lines[1])

with open('output.txt', 'w') as outfile:
    for i in range(n):
        a, b = lines[2 + i * 2], lines[3 + i * 2]
        d, m = map(int, b.split('.'))
        if today - (sum(days[:m - 1]) + d) > 3:
            outfile.write(a + '\n')
