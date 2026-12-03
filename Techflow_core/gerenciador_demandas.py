demandas = []

from utils import validar_email, validar_texto, formatar_cep, validar_prioridade, validar_cpf,valor_prioridade, validar_telefone
from integracoes_api import consultar_cep, consultar_cotacao


def cadastrar_demanda():
    print("=== CADASTRO DE DEMANDA ===")

    while True:
        titulo = input("Título do problema: ")

        if validar_texto(titulo):
            break

        print("O título não pode ficar vazio!")

    while True:
        solicitante = input("Nome do solicitante: ")

        if validar_texto(solicitante):
            break

        print("O nome do solicitante não pode ficar vazio!")


    while True:
        cep = input("CEP: ")
        cep_formatado = formatar_cep(cep)

        if cep_formatado is not None:
           cep = cep_formatado
           break

        print("CEP inválido! Digite 8 números.")

    while True:
        cpf = input("CPF: ")

        if validar_cpf(cpf):
           break

        print("CPF inválido! Digite 11 números.")


    while True:
       telefone = input("Telefone: ")

       if validar_telefone(telefone):
          break

       print("Telefone inválido! Digite um número com 10 ou 11 dígitos.")

    while True:
        email = input("E-mail: ")

        if validar_email(email):
            break

        print("E-mail inválido! Digite novamente.")


    


    while True:
        prioridade = input("Digite a prioridade (1, 2 ou 3): ")

        try:
            prioridade = int(prioridade)
            if validar_prioridade(prioridade):
                valor_base = valor_prioridade(prioridade)
                break

            print("Prioridade inválida! Digite 1, 2 ou 3.")

        except ValueError:
            print("Digite apenas números inteiros!")


    while True:
        cotacao = input("Digite a cotação atual do dólar (R$): ")

        try:
            cotacao = float(cotacao)

            if cotacao > 0:
                break
            else:
                print("A cotação deve ser maior que zero!")


        except ValueError:
            print("Digite um valor numérico válido!")
    valor_estimado_brl = valor_base * cotacao

    demanda = {
        "titulo": titulo,
        "solicitante": solicitante,
        "cep": cep,
        "cpf": cpf,
        "telefone": telefone,
        "prioridade": prioridade,
        "email": email,
        "valor_base": valor_base,
        "cotacao_dolar": cotacao,
        "valor_estimado_brl": valor_estimado_brl
    }

    demandas.append(demanda)

    print("\nDemanda cadastrada com sucesso!")
    print(f"Valor-base: US$ {valor_base:.2f}")
    print(f"Cotação do dólar: R$ {cotacao:.2f}")
    print(f"Valor estimado: R$ {valor_estimado_brl:.2f}")


def listar_demandas():
    print("\n=== DEMANDAS CADASTRADAS ===")
    print("1 - Todas as demandas")
    print("2 - Filtrar por prioridade")

    opcao = input("Escolha uma opção: ")
    if opcao == "2":
        while True:
            try:
                prioridade_filtro = int(input("Digite a prioridade (1, 2 ou 3): "))

                if validar_prioridade(prioridade_filtro):
                    break

                print("Prioridade inválida! Digite 1, 2 ou 3.")

            except ValueError:
                print("Digite apenas números inteiros!")

    elif opcao == "1":
        prioridade_filtro = None

    else:
        print("Opção inválida!")
        return

    encontrou = False
    for demanda in demandas:
        if prioridade_filtro is not None and demanda["prioridade"] != prioridade_filtro:
            continue

        encontrou = True
        print(f"Título: {demanda['titulo']}")
        print(f"Prioridade: {demanda['prioridade']}")
        print(f"Valor estimado: R$ {demanda['valor_estimado_brl']:.2f}")
        print("-" * 30)

    if not encontrou:
        print("Nenhuma demanda encontrada.")


def atualizar_demanda():
    print("\n=== ATUALIZAR DEMANDA ===")

    titulo_busca = input("Digite o título da demanda: ")

    for demanda in demandas:
        if demanda["titulo"] == titulo_busca:
            novo_titulo = input("Digite o novo título: ")

            demanda["titulo"] = novo_titulo

            print("Demanda atualizada com sucesso!")
            return

    print("Demanda não encontrada.")


def excluir_demanda():
    print("\n=== EXCLUIR DEMANDA ===")

    titulo_busca = input("Digite o título da demanda que deseja excluir: ")

    for demanda in demandas:
        if demanda["titulo"] == titulo_busca:
            demandas.remove(demanda)

            print("Demanda excluída com sucesso!")
            return

    print("Demanda não encontrada.")




