PRAZO_URGENTE = "24 horas"
PRAZO_MEDIO = "3 dias"
PRAZO_BAIXO = "7 dias"

prioridade = 0
prazo = ""

quantidade_chamados = int(input("Quantos chamados? "))

for i in range(quantidade_chamados):
    nome_chamado = input("Nome do chamado: ")
    nivel_urgencia = int(input("Urgência (1-3): "))
    if nivel_urgencia == 1:
        prioridade = 3
        prazo = PRAZO_URGENTE

    elif nivel_urgencia == 2:
        prioridade = 2
        prazo = PRAZO_MEDIO

    elif nivel_urgencia == 3:
        prioridade = 1
        prazo = PRAZO_BAIXO

    else:
        print("Urgência inválida! Digite um valor entre 1 e 3.")
        continue

    print(f"{nome_chamado} | Prioridade: {prioridade} | Prazo: {prazo}")