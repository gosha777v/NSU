a = []
b = []
with open('input.txt','r') as infile:
    for line in infile:
        a.append(int(line))
    for i in a:
        if i == 100:
            continue
        else:
            b.append(str(i)+'\n')
with open('output.txt', 'w') as outfile:
    for n in b:
        outfile.write(n)
                  


