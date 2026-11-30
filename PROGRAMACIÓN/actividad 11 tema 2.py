n = 1
i = input("Pares \nImpares\n ")
if i == "Pares":
    i = 0
elif i == "Impares":
    i = 1
while n <= 100:
        print(str(i))
        i = i +2
        n = n + 1