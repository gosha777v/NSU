a = []
c = []
start = 0
with open('input.txt','r') as infile:
    for line in infile:
        a.append(float(line))
days = [31,28,31,30,31,30,31,31,30,31,30,31]
for i in days:
    c.append(str(sum(a[start:start + i])/ i)+'\n')
    start += i 
with open('output.txt', 'w') as outfile:
    for n in c:
        outfile.write(str(n))
    