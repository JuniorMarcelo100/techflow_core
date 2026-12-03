from utils import validar_texto

print(validar_texto("Ryan"))
print(validar_texto(""))
print(validar_texto("   "))

from utils import validar_prioridade

print(validar_prioridade(1))
print(validar_prioridade(2))
print(validar_prioridade(3))
print(validar_prioridade(4))
print(validar_prioridade(0))

from utils import formatar_cep

print(formatar_cep("12345678"))
print(formatar_cep("12345-678"))
print(formatar_cep("1234567"))
print(formatar_cep("12345abc"))


from utils import limpar_tela

limpar_tela()

print("Tela limpa com sucesso!")

    