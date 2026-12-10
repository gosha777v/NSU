word = ''
with open('input.txt','r') as infile:
    for line in infile:
        word += line[0]
with open('output.txt', 'w') as outfile:
    outfile.write(word)