import random

pontuacao_f1 = [25, 18, 15, 12, 10, 8, 6, 4, 2, 1]  # Pontuação oficial da F1 (10 primeiros colocados)

# Lista dos GPs se quiser aumentar o numero de corridas só botar mais GPS aqui,tempo_min=media de tempo recente dos p1 durante a era do efeito solo 2022 a 2025,
#tempo_max=tempo minimo com acressimo de 12 min dependendo, todos os tempo estao em segundos,todos os dados foram tirados do site oficial f1
nomes_corridas = [
{"nome": "GP da Austrália - Circuito de Albert Park", "tempo_min": 6344.5, "tempo_max": 7064.5, "voltas": 57}, {"nome": "GP da China - Circuito Internacional de Xangai", "tempo_min": 5843.75, "tempo_max": 6563.75, "voltas": 56},
{"nome": "GP do Japão - Circuito de Suzuka", "tempo_min": 7038, "tempo_max": 7758, "voltas": 53}, {"nome": "GP do Bahrein - Circuito Internacional do Bahrein", "tempo_min": 5683.5, "tempo_max": 6403.5, "voltas": 57},
{"nome": "GP da Arábia Saudita - Circuito de Jeddah-Corniche", "tempo_min": 4911, "tempo_max": 5631, "voltas": 50}, {"nome": "GP de Miami - Autódromo Internacional de Miami", "tempo_min": 5425.75, "tempo_max": 6145.75, "voltas": 57},
{"nome": "GP da Emilia Romagna - Autódromo Enzo e Dino Ferrari (Imola)", "tempo_min": 5439.75, "tempo_max": 6159.75, "voltas": 63}, {"nome": "GP de Mônaco - Circuito de Monte Carlo", "tempo_min": 7037.75, "tempo_max": 7757.75, "voltas": 78},
{"nome": "GP da Espanha - Circuito de Barcelona-Catalunha", "tempo_min": 5499, "tempo_max": 6219, "voltas": 66}, {"nome": "GP do Canadá - Circuito Gilles-Villeneuve", "tempo_min": 5820, "tempo_max": 6540, "voltas": 70},
{"nome": "GP da Áustria - Red Bull Ring (Spielberg)", "tempo_min": 5072, "tempo_max": 5792, "voltas": 70}, {"nome": "GP da Inglaterra - Circuito de Silverstone", "tempo_min": 6042.5, "tempo_max": 6762.5, "voltas": 52},
{"nome": "GP da Bélgica - Circuito de SPA Francorchamps", "tempo_min": 5005.75, "tempo_max": 5725.75, "voltas": 44}, {"nome": "GP da Hungria - Hungaroring", "tempo_min": 5866.75, "tempo_max": 6586.75, "voltas": 70},
{"nome": "GP da Holanda - Circuito de Park Zandvoort", "tempo_min": 6630.67, "tempo_max": 7350.67, "voltas": 72}, {"nome": "GP da Itália - Autódromo de Monza", "tempo_min": 4576.34, "tempo_max": 5296.34, "voltas": 53},
{"nome": "GP do Azerbaijão - Circuito Urbano de Baku", "tempo_min": 5595.34, "tempo_max": 6315.34, "voltas": 51}, {"nome": "GP de Singapura - Circuito Urbano de Marina Bay", "tempo_min": 6596.67, "tempo_max": 7316.67, "voltas": 62},
{"nome": "GP dos Estados Unidos - Circuito das Américas (COTA)", "tempo_min": 5854, "tempo_max": 6574, "voltas": 56}, {"nome": "GP do México - Autódromo Hermanos Rodríguez", "tempo_min": 6441, "tempo_max": 7161, "voltas": 71},
{"nome": "GP de São Paulo - Autódromo de Interlagos", "tempo_min": 6845.67, "tempo_max": 7565.67, "voltas": 69}, {"nome": "GP de Las Vegas - Las Vegas Street Circuit", "tempo_min": 5286.34, "tempo_max": 6006.34, "voltas": 50},
{"nome": "GP do Qatar - Circuito Internacional de Losail", "tempo_min": 5456.34, "tempo_max": 6176.34, "voltas": 57}, {"nome": "GP de Abu Dhabi - Circuito de Yas Marina", "tempo_min": 5227, "tempo_max": 5947, "voltas": 58} ]

class Piloto:# Classe Piloto primo da struct
    def __init__(self, nome, nacionalidade, equipe):
        self.nome = nome
        self.nacionalidade = nacionalidade
        self.equipe = equipe
        self.pontos = 0
        self.vitorias = 0
        self.tempo_total = None
        self.melhor_volta = None
        self.voltas = []  # lista de tempos por volta
        self.volta_dnf = None
        self.dnf = False  # Se abandonou a prova
        self.motivo_dnf = None# Motivo do abandono
        self.advertencias_track = 0 # Contador de advertências por Track Limits(limites da curva)
        self.black_flag = False# Indica se o piloto foi desclassificado
        self.pneu_atual = None
        self.voltas_pneu = 0
        self.pit_stops = []  # lista de (volta, pneu)

    def apresentar(self):
        print(f"{self.nome} ({self.nacionalidade}, {self.equipe}) - Pontos: {self.pontos} | Vitórias: {self.vitorias}")

# Lista de pilotos sem quiser só adicionar mais corredores aqui
pilotos = [
    Piloto("Lando Norris", "Britânico", "McLaren"), Piloto("Oscar Piastri", "Australiano", "McLaren"),
    Piloto("Max Verstappen", "Neerlandês", "Red Bull"), Piloto("Yuki Tsunoda", "Japonês", "Red Bull"),
    Piloto("Lewis Hamilton", "Britânico", "Ferrari"), Piloto("Charles Leclerc", "Monegasco", "Ferrari"),
    Piloto("George Russell", "Britânico", "Mercedes Petronas"), Piloto("Kimi Antonelli", "Italiano", "Mercedes Petronas"),
    Piloto("Fernando Alonso", "Espanhol", "Aston Martin"), Piloto("Lance Stroll", "Canadense", "Aston Martin"),
    Piloto("Gabriel Bortoleto", "Brasileiro", "Kick Sauber"), Piloto("Nico Hulkenberg", "Alemão", "Kick Sauber"),
    Piloto("Liam Lawson", "Neozelandês", "RACING Bulls"), Piloto("Isack Hadjar", "Francês", "RACING Bulls"),
    Piloto("Esteban Ocon", "Francês", "Haas"), Piloto("Oliver Bearman", "Britânico", "Haas"),
    Piloto("Franco Colapinto", "Argentino", "Alpine"), Piloto("Pierre Gasly", "Francês", "Alpine"),
    Piloto("Alex Albon", "Tailandês", "Williams"), Piloto("Carlos Sainz", "Espanhol", "Williams")
]

corridas_realizadas = 0 # Controle de corrida realizadas uma variável global para não ter reset sempre q voltar ao menu
CHANCE_DNF_BASE = 0.08 # 8% de chance talvez diminuir o valor
MOTIVOS_DNF = ["Colisão", "Falha mecânica", "Problema no motor", "Colisão por Aquaplanagem","Retirada Voluntaria","Quebra da caixa de câmbio",
"Falha nos freios","Superaquecimento","Estouro de pneu","Batida na barreira de proteção ","Curto Circuito","Danos ao Chassi"]

CONFIG_CLIMA = {
    "Sol": {"dnf_extra": 0.0, "mod_tempo": 1.0, "emoji": "☀️"},
    "Chuva Leve": {"dnf_extra": 0.05, "mod_tempo": 1.05, "emoji": "🌧️"}, # base+5% DNF, 5% mais lento ,talvez redizir o dnf das duas chuvas
    "Chuva Forte": {"dnf_extra": 0.15, "mod_tempo": 1.15, "emoji": "⛈️"} # base+15% DNF, 15% mais lento
}

PNEUS = { #aderencia= a influencia no tempo por volta , durabilidade= a quantidade de voltas que o pneus possa ser usado
    "Macio": {"aderencia": 1.0, "durabilidade": 20},
    "Médio": {"aderencia": 1.05, "durabilidade": 35},
    "Duro": {"aderencia": 1.08, "durabilidade": 55},
    "Intermediário": {"aderencia": 1.06, "durabilidade": 30},
    "WET": {"aderencia": 1.10, "durabilidade": 40},
}
def gerar_clima_corrida():
    clima = random.choice(list(CONFIG_CLIMA.keys()))# gera a aleatoridade do clima
    mod_clima = CONFIG_CLIMA[clima]
    return clima, mod_clima

def simular_voltas(piloto, info, mod_clima_atual, clima_atual): #simula volta individuas e gera o tempo com base nos parametros
    voltas = []#lista q armazena voltas de cada piloto
    fez_pit_stop = False  # Controla se o piloto já fez pit stop

# Verifica se pit stop é obrigatório apenas para clima seco,tive q fazer pq com clima generico dava erro
    pit_stop_obrigatorio = (PNEUS["Duro"]["durabilidade"] > info["voltas"]) and clima_atual == "Sol"

    for v in range(info["voltas"]):#gera volta individuais
      if piloto.dnf and v  >= piloto.volta_dnf: #interrompe a simulação das voltas de um piloto quando ele sofre um DNF
        break

      media_volta = random.uniform(info["tempo_min"], info["tempo_max"]) / info["voltas"]#calculo de tempo por voltas
      tempo_volta = media_volta * mod_clima_atual["mod_tempo"]#adiçao do multiplicador do tempo provavelmente o de pneu tmb

      pneu_info = PNEUS[piloto.pneu_atual]#puxa o tipo de pneu equipado e seus status
      tempo_volta *= pneu_info["aderencia"]#aplica o status de tempo
      tempo_volta *= random.uniform(0.97, 1.03)  # variação piloto +/-3% no tempo ou seja uma janela de 3 pra meno ou pra mais nesse tempo
      voltas.append(tempo_volta)#armazena os dados
      piloto.voltas_pneu += 1# Contador de voltas com o mesmo pneu

# Pit stop obrigatório garante q todos façam pelo menos 1,Janela segura para pit stop com inicio sempre na volta 18 ate o (total de voltas do gp-10)
      if pit_stop_obrigatorio and not fez_pit_stop and 18 <= v <= info["voltas"] - 10:

# Forçar pit stop com 25% de chance de ocorrer em qualquer volta dentro da janela,se n força na ultima volta da janela
          if random.random() < 0.25 or v == info["voltas"] - 11:  # originalmente era 40%, mais dificultava o equilibrio em gps com +/-voltas,por gerar os pit no começo da janela
              voltas[-1] += 20
              pneu_antigo = piloto.pneu_atual
              if clima_atual == "Sol":
                  opcoes_pneu = ["Macio", "Médio"]
              else:
                  opcoes_pneu = ["Intermediário", "WET"]
              novo_pneu = random.choice(opcoes_pneu)
              piloto.pneu_atual = novo_pneu
              piloto.voltas_pneu = 0
              piloto.pit_stops.append((v + 1, pneu_antigo, novo_pneu))
              fez_pit_stop = True
              continue

# PIT STOP normal automático quando chegar no limite de durabilidade, Só calcula pit stop se não houve DNF
      if not piloto.dnf and piloto.voltas_pneu >= pneu_info["durabilidade"] and v < info["voltas"] - 1:
          voltas[-1] += 20#tempo do pit stop 20sec
          pneu_antigo = piloto.pneu_atual
          if clima_atual == "Sol":
              opcoes_pneu = ["Macio", "Médio", "Duro"]
          else:
              opcoes_pneu = ["Intermediário", "WET"]
          novo_pneu = random.choice(opcoes_pneu)#randomiza a escolha
          piloto.pneu_atual = novo_pneu
          piloto.voltas_pneu = 0#zera o numero de voltas do pneu
          piloto.pit_stops.append((v + 1, pneu_antigo, novo_pneu))# registrar os pneus no pit stop (na volta seguinte ao pit)
          fez_pit_stop = True

    piloto.voltas = voltas#atualiza o objeto
    if voltas:  # Só calcula tempo total se houver voltas
        piloto.tempo_total = sum(voltas)#calcula o tempo total que o piloto levou para completar toda a corrida somando as voltas
        piloto.melhor_volta = min(voltas)#examina todos os elementos da lista voltas e retorna o menor valor encontrado(melhor volta)
    else:
        piloto.tempo_total = float('inf')
        piloto.melhor_volta = float('inf')
    return voltas

def simular_corrida(numero_corrida):
    global corridas_realizadas
    info = nomes_corridas[numero_corrida - 1]# passagem para ir eliminado nome q já foram usados
    clima, mod_clima = gerar_clima_corrida()# chama a funcao para sortar o clima e tras suas propriedades

    clima_atual = clima# Variáveis de controle do clima
    mod_clima_atual = mod_clima
    mudancas_clima = []  # Para registrar as mudanças

    # Sistema de mudança de clima
    mudanca_clima_possivel = {"Sol": ["Chuva Leve", "Chuva Forte"],"Chuva Leve": ["Sol", "Chuva Forte"],"Chuva Forte": ["Chuva Leve"] }

    # Pre-calcular mudanças de clima para toda a corrida
    for volta in range(1, info["voltas"] + 1):
        if volta >= 10 and random.random() < 0.005:  # Verificar mudança de clima a partir da volta 10 (2% de chance por volta)
            if clima_atual in mudanca_clima_possivel:
                novo_clima = random.choice(mudanca_clima_possivel[clima_atual])
                clima_atual = novo_clima
                mod_clima_atual = CONFIG_CLIMA[novo_clima]
                mudancas_clima.append((volta, clima_atual, mod_clima_atual))

    print(f"\n🏁 {corridas_realizadas + 1:>2}° {info['nome']:<20} | Clima: {clima}{mod_clima['emoji']}")
    if mudancas_clima:
        print("🌦️ Mudanças de clima durante a corrida:")
        for volta, clima, mod in mudancas_clima:
            print(f"   ➡️ Volta {volta}: Clima mudou para {clima} {mod['emoji']}")
    else:
        print("🌤️ Nenhuma mudança de clima nesta corrida.")
    print("================== CLASSIFICAÇÃO =====================")

    resultados = []#lista com os resultados
    abandonos = []#lista dos pilotos com dnf
    eventos_penalidade = []# lista para guardar prints das penalidades

    for piloto in pilotos:# Resetar status antes da corrida
        piloto.tempo_total = None
        piloto.melhor_volta = None
        piloto.dnf = False
        piloto.volta_dnf = None
        piloto.motivo_dnf = None
        piloto.advertencias_track = 0
        piloto.black_flag = False
        piloto.voltas = []
        piloto.pit_stops = []

        if clima_atual == "Sol":
            opcoes_pneu = ["Macio", "Médio", "Duro"]
        else:
            opcoes_pneu = ["Intermediário", "WET"]

        piloto.pneu_atual = random.choice(opcoes_pneu)
        piloto.voltas_pneu = 0
        piloto.pit_stops.append((0, "Nenhum", piloto.pneu_atual))  # Pneu inicial na volta

        # Chance de abandono (DNF)+ possibilidades de mudança por clima
        if random.random() < CHANCE_DNF_BASE + mod_clima["dnf_extra"]:
            piloto.dnf = True
            piloto.volta_dnf = random.randint(1, info["voltas"])  # Sorteia e armazena a volta do abandono
            piloto.motivo_dnf = random.choice(MOTIVOS_DNF)
            abandonos.append(piloto)
            continue

        simular_voltas(piloto, info, mod_clima_atual, clima_atual)#chama a simulaçao de volta para gerar o tempo

        # Sistema de Penalidades usa uma lista com peso para manipular a chance para mudar a probabilidade so mexer em weights de acordo com a ordem
        if random.random() <= 0.30:  # 30% de chance de ocorrer evento(s)
            qtd_eventos = random.choice([1, 2, 3])  # 1 a 3 eventos
            eventos_sorteados = random.choices(["Drive-Through", "Track Limits", "Colisão Grave", "Black Flag"],
                weights=[0.05, 0.17, 0.06, 0.02], k=qtd_eventos )# k= e para pegar um evento unico por piloto, claro dependendo do valor sorteados

            # Para cada evento sorteado, sortear uma volta aleatória
            voltas_eventos = []
            for dt in range(qtd_eventos):
                volta_sorteada = random.randint(1, info["voltas"])
                voltas_eventos.append(volta_sorteada)
        else:
            eventos_sorteados = []  # 70% de chance de nenhum evento
            voltas_eventos = []
        for idx, evento in enumerate(eventos_sorteados):
            volta_evento = voltas_eventos[idx]  # Pega a volta correspondente a este evento

            if piloto.dnf and piloto.volta_dnf is not None and volta_evento >= piloto.volta_dnf: # Não aplicar penalidades após DNF
                continue
            if evento == "Drive-Through":
                if piloto.tempo_total is not None and not piloto.dnf: # Verifica se não é None, garante que a operação matemática (+=) só aconteça se o piloto tem um tempo válido.
                    piloto.tempo_total += 20#atribuiçao da penalidade
                    eventos_penalidade.append(f"   🚨 Volta {volta_evento}: {piloto.nome} recebeu Drive-Through! +20s")

            elif evento == "Track Limits":
                if not piloto.dnf:  # Só conta advertências se não abandonou
                    piloto.advertencias_track += 1
                    if piloto.advertencias_track == 1:
                        eventos_penalidade.append(f"   ⚠️ Volta {volta_evento}: {piloto.nome}: 1ª advertência por exceder Limites da pista!")
                    elif piloto.advertencias_track == 2:
                        eventos_penalidade.append(f"   ⚠️ Volta {volta_evento}: {piloto.nome}: 2ª advertência por exceder Limites da pista!")
                    elif piloto.advertencias_track >= 3:
                        if piloto.tempo_total is not None:  # Verifica se não é None, garante que a operação matemática (+=) só aconteça se o piloto tem um tempo válido.
                          piloto.tempo_total += 3
                          eventos_penalidade.append(f"   ⛔Volta {volta_evento}:  {piloto.nome}: 3ª advertência! +3s por exceder Limites da pista.")
                          piloto.advertencias_track = 0  # Reinicia mesmo se abandonou

            elif evento == "Colisão Grave":
                if piloto.tempo_total is not None and not piloto.dnf: # Verifica se não é None, garante que a operação matemática (+=) só aconteça se o piloto tem um tempo válido.
                    penalidade = random.choice([5, 10])
                    piloto.tempo_total += penalidade
                    eventos_penalidade.append(f"   💥 Volta {volta_evento}: {piloto.nome} sofreu colisão grave! +{penalidade}s")

            elif evento == "Black Flag":
                if not piloto.dnf:  # Só aplica se não estava já abandonado
                    piloto.black_flag = True
                    piloto.dnf = True
                    piloto.volta_dnf = volta_evento
                    piloto.motivo_dnf = "Bandeira Preta"
                    abandonos.append(piloto)
                    eventos_penalidade.append(f"   🚩Volta {volta_evento}:  {piloto.nome} recebeu Bandeira Preta!")
                    break

        resultados.append(piloto)# armazena o tempo pra ordernaçao

    pilotos_validos = [p for p in resultados if not p.black_flag]# Filtrar pilotos válidos (sem black flag)
    pilotos_validos.sort(key=lambda p: p.tempo_total if p.tempo_total else float('inf'))  # Ordenar pelo menor tempo total

    for i, piloto in enumerate(pilotos_validos):  # enumerate e um jeito de interagir com a lista enquanto acessar o índice individualmente
        if i < len(pontuacao_f1):  # len usa o comprimento de lista de pontos para iniciar a distribuição
            pontos = pontuacao_f1[i]
            piloto.pontos += pontos
            if i == 0:  # comeco da distribuição
                piloto.vitorias += 1

    for i, piloto in enumerate(pilotos_validos, start=1):# Mostrar classificação da corrida
        if piloto.tempo_total is not None:  # verifica se nao e vazio
            horas, resto = divmod(piloto.tempo_total, 3600)  # Formata tempo total
            minutos, segundos = divmod(resto, 60)
            tempo_formatado = f"{int(horas):02}h {int(minutos):02}m {segundos:06.3f}s"
        else:
            tempo_formatado = "DNF"
        if piloto.melhor_volta is not None and piloto.melhor_volta != float('inf'): # verifica se nao e vazio
            mv_minutos, mv_segundos = divmod(piloto.melhor_volta, 60)  # Formata melhor volta
            melhor_volta_formatada = f"{int(mv_minutos):02d}m {mv_segundos:06.3f}s"
        else:
            melhor_volta_formatada = "N/A"
        print(
            f"{i}º - {piloto.nome} ({piloto.equipe}) | Tempo Total: {tempo_formatado} | Melhor Volta: {melhor_volta_formatada}")

    posicao_final = len(pilotos_validos) + 1 # Mostrar abandonos no final, mantendo ordem de largada
    for piloto in abandonos:# mantendo a ordem final
        print(f"{posicao_final}º - {piloto.nome} ({piloto.equipe}) | DNF - Motivo: {piloto.motivo_dnf}")
        posicao_final += 1

    if pilotos_validos:# Melhor volta geral e ponto extra (somente se alguém completou a corrida)
        melhor_volta_geral = min(pilotos_validos, key=lambda p: p.melhor_volta)
        posicao_melhor_volta = pilotos_validos.index(melhor_volta_geral) + 1
        mv_min, mv_seg = divmod(melhor_volta_geral.melhor_volta, 60)# Formata minutos e segundos(igual ao resultado da corrida)

        if posicao_melhor_volta <= 10:#codiça para so contar ponto pra 1 dos 10 primeiros
            melhor_volta_geral.pontos += 1
            print(f"\n🏎️ Melhor volta: {melhor_volta_geral.nome} - {int(mv_min):02d}m {mv_seg:06.3f}s (+1 pts extra)")
        else:
            print(f"\n🏎️ Melhor volta: {melhor_volta_geral.nome} - {int(mv_min):02d}m {mv_seg:06.3f}s (+0 pts extra)")
    else:
        print("\n⚠️ Nenhum piloto completou a corrida!")

    if eventos_penalidade:
        print("=======📋 Eventos de Penalidade ========")
        for ev in eventos_penalidade:
            print(ev)

    # Verifica se há (pit stops ou DNFs)pra mostrar,o historico foi refeita por ia por problemas de duplicatas q n consegui resolver por ser burro
    tem_algo_para_mostrar = any(p.pit_stops for p in pilotos) or any(p.dnf for p in pilotos)#mas fui atras de entender o que foi feito e tentar explicar
    if tem_algo_para_mostrar:# Se houver pit stops ou DNFs, executa o bloco abaixo
        print("\n=======📋 Histórico de PITS STOPS E DNF ========")

        pilotos_processados = set()# Usa set pra garantir q cada piloto seja processado apenas uma vez,pelo q entendi ele bloqueia copia de elementos

        for piloto in pilotos:  # Usar a lista original de pilotos para evitar duplicatas
            if piloto in pilotos_processados:#Verifica se o piloto JÁ foi processado
                continue

            pilotos_processados.add(piloto)#adiciona o piloto a uma lista para n ser processado dnv
            eventos = []# Lista para armazenar todos os eventos do piloto

            for pit_stop in piloto.pit_stops:# passa por cada item na lista pit_stops do piloto
                if len(pit_stop) == 3:
                    volta, pneu_antigo, novo_pneu = pit_stop

                    if piloto.dnf and piloto.volta_dnf and volta >= piloto.volta_dnf:# Verificar se o pit stop ocorreu antes do DNF (se houver)
                        continue  # Pular pit stops após DNF

                    if volta == 0:
                        eventos.append((volta, f"Largada com {novo_pneu}"))
                    else:
                        eventos.append((volta, f"Volta {volta}: {pneu_antigo}-->{novo_pneu}"))

            if piloto.dnf and piloto.volta_dnf:# Adicionar DNF apenas uma vez, se aplicável
                eventos.append((piloto.volta_dnf, f"Volta {piloto.volta_dnf}: ❌ DNF - {piloto.motivo_dnf}"))

            eventos.sort(key=lambda x: x[0])  # Ordenar eventos por volta,pelo q entendir e para manter um padrao para os eventos

            if eventos:# Converter para formato de string
                historico = " | ".join(evento[1] for evento in eventos)
                print(f"{piloto.nome} - {historico}")

def simular_temporada():#essa funçao simula todas as corridas n realizadas, ou seja ,se e 2 gp ele simula td a partir da 2 corrida
    global corridas_realizadas  # chama a variável global pra ser manipulada na funcao
    total_corridas = len(nomes_corridas)  # Calcula o total de corridas na temporada, com base na lista nomes_corrida

    if corridas_realizadas >= total_corridas:  # trava para nao passar do limite de de simulacoes
        print("\n⚠️ Todas as corridas já foram simuladas!")
        return

    for i in range(corridas_realizadas, total_corridas):# corridas realizadas+1 e pra conta partir de 1 n 0, e o total pra passar pra próxima corrida
        simular_corrida(i + 1)
        corridas_realizadas += 1

    print("\n🏁 Campeonato finalizado!")
    mostrar_classificacao()
    mostrar_campeao()
    pontuacao_por_equipe()
    mostrar_campea_construtores()

def mostrar_grid():
    print("\n🚦 Grid Atual:\n")
    for piloto in pilotos:
        piloto.apresentar()

def mostrar_classificacao():
    print("\n📊 CAMPEONATO DE PILOTOS:\n")
    ranking = sorted(pilotos, key=lambda p: p.pontos, reverse=True)  # sorted serve como funcao para ordenar a lista criando uma nova,continuna linha de baixo
    for i, piloto in enumerate(ranking, start=1):  # key define as comparacoes,lambda como alternativa para criacao de uma funcao e reverse e pra defenir a ordem como decrescente
        print(f"{i}º lugar - ", end="")
        piloto.apresentar()

def mostrar_campeao():
    campeao = max(pilotos, key=lambda p: p.pontos)  # retorna o maior valor de pontos em comparação com piloto
    print(
        f"\n🏆 CAMPEÃO: {campeao.nome} ({campeao.equipe}) com {campeao.pontos} pontos e {campeao.vitorias} vitória(s)!")

def pontuacao_por_equipe():
    print("\n🔧 CAMPEONATO DE CONTRUTORES:\n")

    equipes = {}  # cria uma espaco para armazenar o nome e os pontos da equipe
    for piloto in pilotos:  # para que cada piloto da lista seja verificado
        if piloto.equipe in equipes:
            equipes[piloto.equipe] += piloto.pontos  # condicao para adicionar os pontos já existente do piloto a lista da equipe pertecente
        else:
            equipes[piloto.equipe] = piloto.pontos  # se a equipe nao estiver na lista usa os pontos para inseri-la usando o nome da equipe como chave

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

        if opcao == "1":  # mostrar o grid
            mostrar_grid()

        elif opcao == "2":  # simular corrida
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

        elif opcao == "3":  # mostrar a classificação
            mostrar_classificacao()
            pontuacao_por_equipe()

        elif opcao == "4":
            simular_temporada()
            break

        elif opcao == "5":  # sair do terminal
            if corridas_realizadas == 0:  # condicao de saída direta sem simular nenhuma vez
                print("Campeonato Cancelado.Nos vemos na próxima temporada.")
                break
            else:  # condicao de saída sem terminar todas as simulações
                print("\n🏁 Campeonato encerrado Inesperadamente.")
                mostrar_classificacao()
                mostrar_campeao()
                pontuacao_por_equipe()
                mostrar_campea_construtores()
                break
        else:
            print("Opção inválida. Tente novamente.")

menu()  # Iniciar o programa