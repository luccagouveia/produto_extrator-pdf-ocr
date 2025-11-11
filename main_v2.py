import os
import fitz
import pytesseract
from PIL import Image
from PyPDF2 import PdfReader, PdfWriter
import io
import unicodedata

# Força a variável TESSDATA_PREFIX
os.environ["TESSDATA_PREFIX"] = r"C:\Users\i922249\AppData\Local\Programs\Tesseract-OCR\tessdata"

# Caminho do executável do Tesseract
pytesseract.pytesseract.tesseract_cmd = r"C:\Users\i922249\AppData\Local\Programs\Tesseract-OCR\tesseract.exe"

# Configuração avançada do Tesseract
custom_config = r'--oem 3 --psm 6'

# Função para normalizar texto (remove acentos e coloca em minúsculas)
def normalizar(texto):
    return ''.join(c for c in unicodedata.normalize('NFD', texto)
                   if unicodedata.category(c) != 'Mn').lower()

def extrair_paginas_por_ocr(pdf_path, palavras_chave):
    doc = fitz.open(pdf_path)
    paginas_relevantes = []
    log_detalhado = []
    texto_completo = []

    print("\n🔍 Iniciando OCR nas páginas...")

    for i, page in enumerate(doc):
        pix = page.get_pixmap()
        img_bytes = pix.tobytes("png")
        img = Image.open(io.BytesIO(img_bytes))

        # Pré-processamento da imagem
        img = img.convert("L")  # tons de cinza
        img = img.point(lambda x: 0 if x < 128 else 255, '1')  # binarização simples

        # OCR com configuração avançada
        texto = pytesseract.image_to_string(img, lang="por", config=custom_config)
        texto_completo.append(f"Página {i+1}:\n{texto}\n{'-'*40}\n")

        # Normaliza texto e palavras-chave
        texto_normalizado = normalizar(texto)
        encontrou = [p for p in palavras_chave if normalizar(p) in texto_normalizado]

        if encontrou:
            paginas_relevantes.append(i)
            log_detalhado.append(f"Página {i+1}: encontrou {', '.join(encontrou)}")
            print(f"✅ Página {i+1} contém: {', '.join(encontrou)}")

    # Salva todo o texto extraído para auditoria
    with open(".output/texto_extraido.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(texto_completo))

    return paginas_relevantes, log_detalhado

def extrair_paginas(pdf_path, paginas_indices, output_path):
    reader = PdfReader(pdf_path)
    writer = PdfWriter()
    for i in paginas_indices:
        writer.add_page(reader.pages[i])
    with open(output_path, "wb") as f:
        writer.write(f)

# Configuração das pastas
pasta_data = ".data"
pasta_output = ".output"
os.makedirs(pasta_output, exist_ok=True)

# Busca PDFs na pasta .data
arquivos_pdf = [f for f in os.listdir(pasta_data) if f.lower().endswith(".pdf")]
if not arquivos_pdf:
    print("⚠ Nenhum arquivo PDF encontrado na pasta .data")
    exit()

print("\nArquivos encontrados:")
for idx, nome in enumerate(arquivos_pdf, start=1):
    print(f"{idx}. {nome}")

opcao = input("\nDigite o número do arquivo que deseja processar: ")
try:
    indice = int(opcao) - 1
    pdf_entrada = os.path.join(pasta_data, arquivos_pdf[indice])
except (ValueError, IndexError):
    print("⚠ Opção inválida.")
    exit()

print("\nDigite as palavras-chave separadas por vírgula.")
palavras = input("Palavras-chave: ").split(",")
palavras = [p.strip() for p in palavras]

# Processa OCR
paginas_filtradas, log_detalhado = extrair_paginas_por_ocr(pdf_entrada, palavras)

if paginas_filtradas:
    output_pdf = os.path.join(pasta_output, "pdf_filtrado.pdf")
    extrair_paginas(pdf_entrada, paginas_filtradas, output_pdf)
    print(f"\n✅ PDF gerado com {len(paginas_filtradas)} páginas filtradas: {output_pdf}")

    log_path = os.path.join(pasta_output, "log_extracao.txt")
    with open(log_path, "w", encoding="utf-8") as log_file:
        log_file.write("\n".join(log_detalhado))
    print(f"📄 Log salvo em: {log_path}")
else:
    print("\n⚠ Nenhuma página encontrada com as palavras-chave.")