try:
    a = []
    with open('input.txt','r') as infile:
        for line in infile:
            a.append(line)
        b = int(a[0])
        a = a[1:]
        if len(a) == b: 
            c = 'YES'
        else:
            c = 'NO'
    with open('output.txt', 'w') as outfile:
        outfile.write(c)
except ValueError:
    print("ERROR")   



