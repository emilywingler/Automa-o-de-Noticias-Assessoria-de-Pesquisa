import requests
import funcoesScrapping as fs
from bs4 import BeautifulSoup
import transformers
from transformers import pipeline, AutoTokenizer
from transformers import BartTokenizer

# Site Fapes
link = "https://fapes.es.gov.br/Noticias"

# Define os cabeçalhos HTTP para a requisição
headers = {"User-Agent" : "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.3"}

# trabalha com o link de noticias geral da FAPES
site_FAPES = fs.configuracao_do_link(link, headers)

# pega todos os links de noticias
pesquisa = site_FAPES.find_all("a", class_ = "link-color-color")

# cria a lista de links de noticias
links_noticias = fs.lista_links(pesquisa)

# cria a lista que vai armazenar os dicionarios de noticias com o texto já processado
lista_de_noticias = []

# para cada link de noticia, pega o conteudo e armazena em um dicionario
for i in links_noticias:
    site = fs.configuracao_do_link(i, headers)

    pesquisa = site.find("div", class_="clearfix body-part")
    titulo = site.find("h4", class_ = "title-news title-noticia-header title-color-color title-family-font-family title-font-size")

    dicionario = {
        "titulo": titulo.get_text() if titulo else "Sem título",
        "texto": pesquisa.get_text() if pesquisa else "Sem conteúdo",
        "link" : i,
        "resumo" : ""
    }

    lista_de_noticias.append(dicionario)

# envia essa lista de noticias para o arquivo fapes.txt para conferência e reescreve o arquivo semanalmente

# Resumir as notícias usando um modelo pré-treinado da Hugging Face
tokenizer = BartTokenizer.from_pretrained("facebook/bart-large-cnn")
pipe = pipeline("summarization", model="facebook/bart-large-cnn", tokenizer="facebook/bart-large-cnn")

lista_de_noticias[0]['resumo'] = pipe(
    lista_de_noticias[0]['texto'],
    max_length=500,
    min_length= 150,# número máximo de *tokens de saída*,   # número mínimo de *tokens de saída*
    do_sample=False,  # opcional, mantém deterministicamente a saída
    early_stopping = True
)

with open("conferencia/fapes.txt", "w", encoding="utf-8") as arquivo:
    for noticia in lista_de_noticias:
        arquivo.write(f"Título: {noticia['titulo']}\n\n")
        arquivo.write(f"Link: {noticia['link']}\n\n")
        arquivo.write(f"Texto: {noticia['texto']}\n\n")
        arquivo.write(f"Resumo: {noticia['resumo']}\n\n")
        arquivo.write("\n" + "="*80 + "\n\n\n")
