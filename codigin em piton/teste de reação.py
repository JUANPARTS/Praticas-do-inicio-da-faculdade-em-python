import random, time

print("PREPARE-SE")
time.sleep(random.uniform(2, 5))

print("AGORA,PRECIONE O BOTÃO")
inicio = time.time()
input()
fim = time.time()
tempo = fim - inicio

print(f"SEU TEMPO DE REAÇÃO FOI {tempo:.3f}s")