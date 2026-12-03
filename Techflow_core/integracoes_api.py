import urllib.request
import urllib.error
import json


def consultar_cep(cep):
    """Consulta um CEP na API ViaCEP."""

    cep = cep.replace("-", "").replace(".", "").replace(" ", "")

    if len(cep) != 8 or not cep.isdigit():
        print("CEP inválido! Digite 8 números.")
        return None

    url = f"https://viacep.com.br/ws/{cep}/json/"

    try:
        resposta = urllib.request.urlopen(url, timeout=10)
        conteudo = resposta.read()
        dados = json.loads(conteudo.decode("utf-8"))

        if "erro" in dados:
            print("CEP não encontrado.")
            return None

        return dados

    except urllib.error.URLError:
        print("Erro de conexão com o ViaCEP.")
        return None

    except json.JSONDecodeError:
        print("Erro ao interpretar os dados do ViaCEP.")
        return None


def consultar_cotacao():
    """Consulta a cotação atual do dólar em reais."""

    url = "https://economia.awesomeapi.com.br/json/last/USD-BRL"

    try:
        resposta = urllib.request.urlopen(url, timeout=10)
        conteudo = resposta.read()
        dados = json.loads(conteudo.decode("utf-8"))

        cotacao = float(dados["USDBRL"]["bid"])

        return cotacao

    except urllib.error.URLError:
        print("Erro de conexão com a AwesomeAPI.")
        return None

    except (json.JSONDecodeError, KeyError, ValueError):
        print("Erro ao interpretar a cotação do dólar.")
        return None


# TESTE DAS DUAS APIs
if __name__ == "__main__":

    print("=== TESTE DE INTEGRAÇÃO COM APIs ===")

    print("\nConsultando CEP...")

    resultado_cep = consultar_cep("01001000")

    if resultado_cep:
        print("CEP:", resultado_cep["cep"])
        print("Logradouro:", resultado_cep["logradouro"])
        print("Bairro:", resultado_cep["bairro"])
        print("Cidade:", resultado_cep["localidade"])
        print("Estado:", resultado_cep["uf"])

    print("\nConsultando cotação do dólar...")

    resultado_cotacao = consultar_cotacao()

    if resultado_cotacao is not None:
        print(f"Dólar: R$ {resultado_cotacao:.2f}")

        