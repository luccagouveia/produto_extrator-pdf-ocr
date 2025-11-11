import pdfplumber
from PyPDF2 import PdfReader, PdfWriter
import fitz  # PyMuPDF

def extrair_paginas_por_referencia(pdf_path, palavras_chave):
    """Extrai páginas que contêm as palavras-chave no texto."""
    paginas_relevantes = []

    with pdfplumber.open(pdf_path) as pdf:
        for i, pagina in enumerate(pdf.pages):
            texto = pagina.extract_text()
            if texto and any(palavra.lower() in texto.lower() for palavra in palavras_chave):
                paginas_relevantes.append(i)

    return paginas_relevantes

def verificar_paginas_com_imagens(pdf_path):
    """Retorna índices das páginas que possuem imagens."""
    doc = fitz.open(pdf_path)
    paginas_com_imagens = []

    for i in range(len(doc)):
        if doc[i].get_images():  # Se houver imagens na página
            paginas_com_imagens.append(i)

    return paginas_com_imagens

def extrair_paginas(pdf_path, paginas_indices, output_path):
    """Gera um novo PDF com as páginas filtradas."""
    reader = PdfReader(pdf_path)
    writer = PdfWriter()

    for i in paginas_indices:
        writer.add_page(reader.pages[i])

    with open(output_path, "wb") as f:
        writer.write(f)