from bs4 import BeautifulSoup
import requests

def configuracao_do_link(link, headers):
    """
    Faz uma requisição HTTP GET ao link especificado e retorna o conteúdo HTML processado com o BeautifulSoup.
    Caso o link não esteja correto ele o retorna evitando uma big trace log

    Args:
        link (str): URL do site a ser acessado.
        headers (dict): Cabeçalhos HTTP a serem enviados na requisição (ex: para simular um navegador).

    Returns:
        BeautifulSoup: Objeto com o conteúdo HTML parseado, pronto para scraping.

    Raises:
        requests.exceptions.RequestException: Se ocorrer erro na requisição HTTP.
    """
    try:
        requisicao = requests.get(link, headers=headers, timeout=10)
        requisicao.raise_for_status()
        site = BeautifulSoup(requisicao.text, 'html.parser')
        return site
    except requests.exceptions.RequestException as e:
        print(f"Erro ao acessar {link}: {e}")
        return None
    return site

def lista_links(pesquisa):
    """
    Gera uma lista de URLs de notícias a partir dos elementos HTML fornecidos.
    Args:
        pesquisa (ResultSet): Conjunto de elementos HTML contendo os links das notícias.
    Returns:
        list: Lista de URLs formatadas das notícias.
    """
    lista = []
    for i in pesquisa:
        if (i.text != "Leia mais"):
            texto = i.text.replace(": ", "-")
            texto = texto.replace(" ", "-")
            texto = texto.replace(",", "-")
            texto = texto.replace(", ", "-")
            
            texto = texto.replace("ç", "c")
            texto = texto.replace("ã", "a")
            texto = texto.replace("á", "a")
            texto = texto.replace("é", "e")
            texto = texto.replace("ó", "o")
            texto = texto.replace("í", "i")
            texto = texto.replace("ú", "u")
            texto = texto.replace("à", "a")
            texto = texto.replace("â", "a")
            texto = texto.replace("ê", "e")
            texto = texto.replace("ô", "o")
            texto = texto.replace("õ", "o")
            texto = texto.replace("ü", "u")
            texto = texto.lower()
            url = "https://fapes.es.gov.br/Not%C3%ADcia/" + texto
            lista.append(url)
    return lista