import os


def exibir_cabecalho(titulo):
    """Exibe o título formatado de uma seção no terminal. Recebe titulo (str) e não retorna valor (None)."""
    print(f"\n=== {titulo} ===")

def validar_email(email):
    """Verifica se o e-mail possui estrutura válida com '@' e domínio. Recebe email (str) e retorna bool."""
    if "@" not in email:
        return False

    partes = email.split("@")

    if len(partes) != 2:
        return False

    nome, dominio = partes

    if not nome or "." not in dominio:
        return False

    if dominio.startswith(".") or dominio.endswith("."):
        return False

    return True
    
def validar_texto(texto):
    """Verifica se o texto não está vazio ou contém apenas espaços. Recebe texto (str) e retorna bool."""
    if texto.strip():
        return True
    else:
        return False

def validar_prioridade(prioridade):
    """Verifica se a prioridade informada é 1, 2 ou 3. Recebe prioridade (int) e retorna bool."""
    return prioridade in [1, 2, 3]    

def formatar_cep(cep):
    """Formata um CEP válido para o padrão 00000-000."""

    cep = cep.replace("-", "").replace(".", "").replace(" ", "")

    if len(cep) == 8 and cep.isdigit():
        return f"{cep[:5]}-{cep[5:]}"

    return None

def validar_cpf(cpf):
    """Verifica se o CPF possui 11 dígitos numéricos."""
    cpf = cpf.replace(".", "").replace("-", "").replace(" ", "")

    if len(cpf) == 11 and cpf.isdigit():
        return True

    return False


def validar_telefone(telefone):
    """Verifica se o telefone possui 10 ou 11 dígitos numéricos."""
    telefone = telefone.replace("(", "").replace(")", "")
    telefone = telefone.replace("-", "").replace(" ", "")

    if len(telefone) in [10, 11] and telefone.isdigit():
        return True

    return False


def limpar_tela():
    """Limpa o histórico visual do terminal conforme o sistema operacional. Não recebe parâmetros e retorna None."""
    os.system("cls" if os.name == "nt" else "clear")


def valor_prioridade(prioridade):
    if prioridade == 1:
        return 150
    elif prioridade == 2:
        return 250
    elif prioridade == 3:
        return 350