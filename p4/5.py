try:
    a = []
    with open('input.txt','r') as infile:
        for line in infile:
            a.append(int(line))
        b = a[0]/a[1]+a[2]
    with open('output.txt','w') as outfile:
        outfile.write(str(b))
except ValueError:
    print("Ошибка: введите числовое значение.")
except ZeroDivisionError:
    print("Ошибка: делить на ноль нельзя, второй элемент не может быть равен нулю")
