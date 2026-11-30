asallar = [2,3,5,7]
i = 8
print (asallar)
while True:
    if all(i % x != 0 for x in asallar):
        asallar.append(i)
        print (i)
    i += 1