
import gerenciador_demandas


from utils import (
    exibir_cabecalho,
    validar_email,
    validar_texto,
    validar_prioridade,
    formatar_cep,
    limpar_tela,
)

exibir_cabecalho("TechFlow Core")


email = input("Digite um e-mail: ")


while not validar_email(email):
    print("E-mail inválido! Tente novamente.")
    email = input("Digite um e-mail: ")

print("E-mail válido!")






def exibir_menu():
    """Exibe as opções principais do sistema."""

    limpar_tela()
    exibir_cabecalho("TECHFLOW CORE")

    print("1 - Cadastrar demanda")
    print("2 - Listar demandas")
    print("3 - Atualizar demanda")
    print("4 - Excluir demanda")
    print("0 - Sair")

def executar_menu():
    """Executa a operação escolhida no menu."""
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        gerenciador_demandas.cadastrar_demanda()

    elif opcao == "2":
        gerenciador_demandas.listar_demandas()

    elif opcao == "3":
        gerenciador_demandas.atualizar_demanda()

    elif opcao == "4":
        gerenciador_demandas.excluir_demanda()


    elif opcao == "0":
        print("Encerrando o TechFlow Core.")
        return False
    
    else:
        print("Opção inválida!")
        
        
    return True
    
while True:
    exibir_menu()

    if not executar_menu():

        break

    input("\nPressione ENTER para continuar...")


