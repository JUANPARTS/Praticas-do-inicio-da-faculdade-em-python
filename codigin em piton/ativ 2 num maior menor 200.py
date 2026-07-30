maior = 0
menor = 0
for i in range(1, 201):
    num = eval(input("digite o {}ºnumero: ".format(i)))
    if (i == 1):  #para servir de ponto de comparaçao inicial
        maior = num
        menor = num
    else:
        if (num > maior):
            maior = num
        if (num < menor):
            menor = num

print("o maior numero registado,foi {} .".format(maior))
print("o menor numero registado,foi {} .".format(menor))
