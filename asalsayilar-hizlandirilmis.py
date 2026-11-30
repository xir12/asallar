from karekok import karekok
asallar = [2,3,5,7]
i = 8
print (asallar)
while True:
	kok=karekok(i)
	if all(i % x != 0 for x in asallar if x <= kok):
		asallar.append(i)
		print(i)
	i += 1