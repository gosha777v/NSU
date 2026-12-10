with open('input.txt','r') as infile:
    with open('output.txt', 'w') as outfile:
        for line in infile:
            if len(line[:-1]) > 20:
                outfile.write(line)