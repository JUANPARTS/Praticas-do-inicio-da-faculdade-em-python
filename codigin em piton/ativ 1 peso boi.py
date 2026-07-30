maior=0
menor=0
for i in range(1,51):
    peso=float(input("peso do {}º boi: ".format(i)))
    if(i == 1):#para servir de ponto de comparaçao inicial
        maior = peso
        menor = peso
    else:
        if(peso > maior):
            maior = peso
        if(peso  < menor):
             menor = peso

print("o boi mais pesado registado,possui{} KG".format(maior))
print("o boi mais leve registado,possui {} KG".format(menor))

print("o boi mais pesado registado,possui {} KG".format(maior))
print("o boi mais leve registado,possui {} KG".format(menor))
