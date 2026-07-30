n = int(input("Digite a quantidade de produtos: "))

for i in range(n):
  codigo = input(f"Digite o código do produto {i+1}: ")
  nome = input(f"Digite o nome do produto {i+1}: ")
  preco = float(input(f"Digite o preço do produto {i+1}: "))
  quantidade = int(input(f"Digite a quantidade vendida do produto {i+1}: "))

  preco_total = preco * quantidade
  print(f"Produto {i+1}:")
  print(f"Código: {codigo}")
  print(f"Nome: {nome}")
  print(f"Preço Total: R$ {preco_total:.2f}")
  print("-" * 15)  # Linha separadora
