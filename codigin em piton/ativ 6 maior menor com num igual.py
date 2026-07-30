n = int(input("Digite a quantidade de números: "))

maior = float('-inf')  # Inicializa com o menor valor possível para garantir que o primeiro número seja maior
menor = float('inf')  # Inicializa com o maior valor possível para garantir que o primeiro número seja menor
#em resumo esse esquema com o inf não vai deixar o codigo quebra com numeros negativos

for i in range(n):
  num = float(input(f"Digite o número {i+1}: "))  # aqui o i+1 e aquele esquema de posiçao do vetor+1

  if (num > maior):
    maior = num
  if (num < menor):
    menor = num

# Verifica a igualdade dos números após o loop
if maior == menor:
  print(f"Todos os números digitados são iguais a {maior}.")
else:
  print(f"O maior número digitado foi: {maior}")
  print(f"O menor número digitado foi: {menor}")

