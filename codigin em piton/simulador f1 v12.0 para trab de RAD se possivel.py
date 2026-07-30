import random

pontuacao_f1 = [25, 18, 15, 12, 10, 8, 6, 4, 2, 1]# Pontuação oficial da F1 (10 primeiros colocados)

# Lista dos GPs se quiser aumentar o numero de corridas só botar mais GPS aqui 
nomes_corridas = [
    "GP do Bahrein", "GP da Arábia Saudita", "GP da Austrália","GP de Mônaco", 
    "GP da Inglaterra", "GP de China",  "GP de Japão",   "GP de Miami", 
    "GP de Espanha",    "GP de Canadá",   "GP de Bélgica", "GP de Brasil", 
    "GP de Abu Dhabi"
]
# Classe Piloto
class Piloto:
    def __init__(self, nome, nacionalidade, equipe):
        self.nome = nome
        self.nacionalidade = nacionalidade
        self.equipe = equipe
        self.pontos = 0
        self.vitorias = 0
        self.tempo_total = None
        self.melhor_volta = None
        self.dnf = False  # Se abandonou a prova
        self.motivo_dnf = None  # Motivo do abandono

    def apresentar(self):
        print(f"{self.nome} ({self.nacionalidade} , {self.equipe}) - Pontos: {self.pontos} | Vitórias: {self.vitorias}")

# Lista de pilotos sem quiser só adicionar mais corredores aqui
pilotos = [
    Piloto("Lando Norris", "Britânico", "McLaren"),
    Piloto("Oscar Piastri", "Australiano", "McLaren"),
    Piloto("Max Verstappen", "Neerlandês", "Red Bull"),
    Piloto("Yuki Tsunoda", "Japonês", "Red Bull"),
    Piloto("Lewis Hamilton", "Britânico", "Ferrari"),
    Piloto("Charles Leclerc", "Monegasco", "Ferrari"),
    Piloto("George Russell", "Britânico", "Mercedes Petronas"),
    Piloto("Kimi Antonelli", "Italiano", "Mercedes Pretonas"),
    Piloto("Fernando Alonso", "Espanhol", "Aston Martin"),
    Piloto("Lance Stroll", "Canadense", "Aston Martin"),
    Piloto("Gabriel Bortoleto", "Brasileiro", "Kick Sauber"),
    Piloto("Nico Hulkenberg", "Alemão", "Kick Sauber"),
    Piloto("Liam Lawson", "Neozelandês", "RACING Bulls"),
    Piloto("Isack Hadjar", "Francês", "RACING Bulls"),
    Piloto("Esteban Ocon", "Francês", "Haas"),
    Piloto("Oliver Bearman", "Britânico", "Haas"),
    Piloto("Franco Colapinto", "Argentino", "Alpine"),
    Piloto("Pierre Gasly", "Francês", "Alpine"),
    Piloto("Alex Albon", "Tailandês", "Williams"),
    Piloto("Carlos Sainz", "Espanhol", "Williams")
]
# Controle de corrida realizadas uma variável global para não ter reset sempre q voltar ao menu 
corridas_realizadas = 0

# Simulação de corrida
def simular_corrida(numero_corrida):
    nome_corrida = nomes_corridas[numero_corrida - 1]#passagem para ir eliminado nome q já foram usados 
    print(f"\n🏁 {corridas_realizadas+1}°{nome_corrida}")

    resultados = []
    abandonos = []

    for piloto in pilotos: # Resetar status antes da corrida
        piloto.tempo_total = None
        piloto.melhor_volta = None
        piloto.dnf = False
        piloto.motivo_dnf = None

        # Chance de abandono (DNF)
        if random.random() < 0.15:  # 15% de chance talvez diminuir o valor
            piloto.dnf = True
            piloto.motivo_dnf = random.choice(["Colisão", "Falha mecânica", "Problema no motor"])
            abandonos.append(piloto)
            continue

        minutos = random.randint(90, 120)# Tempo total aleatório (1h30 a 2h)
        segundos = random.randint(0, 59)
        milissegundos = random.uniform(0, 0.999)
        piloto.tempo_total = minutos * 60 + segundos + milissegundos  # armazenar em segundos para facilitar ordenação

        melhor_volta_seg = random.uniform(75.0, 100.0)  #  melhor volta aleatório 1min15s a 1min40s
        piloto.melhor_volta = melhor_volta_seg

        resultados.append(piloto)#armazena o tempo pra ordernaçao

    resultados.sort(key=lambda p: p.tempo_total)# Ordenar pelo menor tempo total

    for i, piloto in enumerate(resultados):#enumerate e um jeito de interagir com a lista enquanto acessar o índice individualmente
        if i < len(pontuacao_f1):#len usa o comprimento de lista de pontos para iniciar a distribuição 
            pontos = pontuacao_f1[i]
            piloto.pontos += pontos
            if i == 0:#comeco da distribuição 
                piloto.vitorias += 1
        # Melhor volta geral
        melhor_volta_geral = min(resultados, key=lambda p: p.melhor_volta)

        # Mostrar classificação da corrida
    for i, piloto in enumerate(resultados, start=1):
        horas, resto = divmod(piloto.tempo_total, 3600)  # Formata total volta
        minutos, segundos = divmod(resto, 60)
        tempo_formatado = f"{int(horas):02}h {int(minutos):02}m {segundos:06.3f}s"

        mv_minutos, mv_segundos = divmod(piloto.melhor_volta, 60)  # Formata melhor volta
        melhor_volta_formatada = f"{int(mv_minutos):02d}m {mv_segundos:06.3f}s"

        print(f"{i}º - {piloto.nome} ({piloto.equipe}) | Tempo Total: {tempo_formatado} | Melhor Volta: {melhor_volta_formatada}")

     # Mostrar abandonos no final, mantendo ordem de largada
    posicao_final = len(resultados) + 1
    for piloto in abandonos:  # já na ordem que largaram
      print(f"{posicao_final}º - {piloto.nome} ({piloto.equipe}) | DNF - Motivo: {piloto.motivo_dnf}")
      posicao_final += 1
   
    # Melhor volta geral e ponto extra
    melhor_volta_geral = min(resultados, key=lambda p: p.melhor_volta)
    posicao_melhor_volta = resultados.index(melhor_volta_geral) + 1
    if posicao_melhor_volta <= 10:
        melhor_volta_geral.pontos += 1
        print(f"\n🏎️ Melhor volta: {melhor_volta_geral.nome} - {melhor_volta_geral.melhor_volta:.3f}s (+1 pts extra)")
    else:
        print(f"\n🏎️ Melhor volta: {melhor_volta_geral.nome} - {melhor_volta_geral.melhor_volta:.3f}s (+0 pts extra)")  
    

#simular temporada
def simular_temporada():
    global corridas_realizadas#chama a variável global pra ser manipulada na funcao
    total_corridas = len(nomes_corridas)#Calcula o total de corridas na temporada, com base na lista nomes_corrida

    if corridas_realizadas >= total_corridas:#trava para nao passar do limite de de simulacoes
        print("\n⚠️ Todas as corridas já foram simuladas!")
        return

    for i in range(corridas_realizadas + 1, total_corridas + 1):#corridas realizadas+1 e pra conta partir de 1 n 0, e o total pra passar pra próxima corrida
        simular_corrida(i)
        corridas_realizadas += 1

    print("\n🏁 Campeonato finalizado!")
    mostrar_classificacao()
    mostrar_campeao()
    pontuacao_por_equipe()
    mostrar_campea_construtores()
    
# Mostrar todos os pilotos e pontuação
def mostrar_grid():
    print("\n🚦 Grid Atual:\n")
    for piloto in pilotos:
        piloto.apresentar()

# Classificação geral ordenada
def mostrar_classificacao():
    print("\n📊 CAMPEONATO DE PILOTOS:\n")
    ranking = sorted(pilotos, key=lambda p: p.pontos, reverse=True)#sorted serve como funcao para ordenar a lista criando uma nova,continuna linha de baixo
    for i, piloto in enumerate(ranking, start=1):#key define as comparacoes,lambda como alternativa para criacao de uma funcao e reverse e pra defenir a ordem como decrescente 
        print(f"{i}º lugar - ", end="")
        piloto.apresentar()

# Mostrar campeão da temporada
def mostrar_campeao():
    campeao = max(pilotos, key=lambda p: p.pontos)#retorna o maior valor de pontos em comparação com piloto
    print(f"\n🏆 CAMPEÃO: {campeao.nome} ({campeao.equipe}) com {campeao.pontos} pontos e {campeao.vitorias} vitória(s)!")

# Mostrar pontuação por equipe e equipe campeã ranqueada
def pontuacao_por_equipe():
    print("\n🔧 CAMPEONATO DE CONTRUTORES:\n")

    equipes = {}# cria uma espaco para armazenar o nome e os pontos da eau
    for piloto in pilotos:#para que cada piloto da lista seja verificado
        if piloto.equipe in equipes:
            equipes[piloto.equipe] += piloto.pontos#condicao para adicionar os pontos já existente do piloto a lista da equipe pertecente
        else:
            equipes[piloto.equipe] = piloto.pontos#se a equipe nao estiver na lista usa os pontos para inseri-la usando o nome da equipe como chave

    # Ordenar equipes por pontuação decrescente
    ranking_equipes = sorted(equipes.items(), key=lambda item: item[1], reverse=True)

    for i, (equipe, pontos) in enumerate(ranking_equipes, start=1):
        print(f"{i}º lugar - {equipe}: {pontos} pontos")
def mostrar_campea_construtores():
    equipes = {}
    for piloto in pilotos:
        if piloto.equipe in equipes:
          equipes[piloto.equipe] += piloto.pontos
        else:
          equipes[piloto.equipe] = piloto.pontos

    ranking_equipes = sorted(equipes.items(), key=lambda item: item[1], reverse=True)
    equipe_campea, pontos_campea = ranking_equipes[0]
    print(f"\n🏆 EQUIPE CAMPEÃ: {equipe_campea} com {pontos_campea} pontos!")

# Menu principal
def menu():
    global corridas_realizadas
    total_corridas = len(nomes_corridas)

    while True:
        print("\n📌 MENU")
        print("1 - Apresentar Grid")
        print("2 - Simular Corrida")
        print("3 - Mostrar Classificação Geral")
        print("4 - Simular a Temporada Completa")
        print("5 - Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":#mostrar o grid
            mostrar_grid()

        elif opcao == "2":#simular corrida
            if corridas_realizadas < total_corridas:
                simular_corrida(corridas_realizadas + 1)
                corridas_realizadas += 1

                if corridas_realizadas == total_corridas:
                    print(f"\n🔔 Limite de {corridas_realizadas} corridas atingido.")
                    print("🏁 Campeonato finalizado!")
                    mostrar_classificacao()
                    mostrar_campeao()
                    pontuacao_por_equipe()
                    mostrar_campea_construtores()
                    break
            else:
                print("\n⚠️ Número máximo de corridas já foi atingido.")

        elif opcao == "3":# mostrar a classificação 
            mostrar_classificacao()
            pontuacao_por_equipe()
        elif opcao == "4":
            simular_temporada() 
            break
               
        elif opcao == "5": #sair do terminal 
            if corridas_realizadas== 0: #condicao de saída direta sem simular nenhuma vez
             print("Campeonato Cancelado.Nos vemos na próxima temporada.")
             break
            else:# condicao de saída sem terminar todas as simulações 
             print("\n🏁 Campeonato encerrado manualmente.")
             mostrar_classificacao()
             mostrar_campeao()
             pontuacao_por_equipe()
             mostrar_campea_construtores()
             break
        else:
            print("Opção inválida. Tente novamente.")

menu()# Iniciar o programa