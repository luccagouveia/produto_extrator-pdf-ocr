import os
import fitz
import pytesseract
from PIL import Image
from PyPDF2 import PdfReader, PdfWriter
import io
import unicodedata
from concurrent.futures import ProcessPoolExecutor
from tqdm import tqdm
from functools import partial

# ==========================
# CONFIGURAÇÕES DO TESSERACT
# ==========================
TESSERACT_PATH = r"C:\Users\i922249\AppData\Local\Programs\Tesseract-OCR\tesseract.exe"
TESSDATA_PATH = r"C:\Users\i922249\AppData\Local\Programs\Tesseract-OCR\tessdata"

if not os.path.exists(TESSERACT_PATH):
    raise FileNotFoundError(f"Tesseract não encontrado em: {TESSERACT_PATH}")
if not os.path.exists(TESSDATA_PATH):
    raise FileNotFoundError(f"Pasta tessdata não encontrada em: {TESSDATA_PATH}")

os.environ["TESSDATA_PREFIX"] = TESSDATA_PATH
pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH

custom_config = r'--oem 3 --psm 6'

# ==========================
# FUNÇÕES AUXILIARES
# ==========================
def normalizar(texto):
    return ''.join(c for c in unicodedata.normalize('NFD', texto)
                   if unicodedata.category(c) != 'Mn').lower()

def processar_pagina(page_index, pdf_path, palavras_chave):
    doc = fitz.open(pdf_path)
    page = doc[page_index]
    pix = page.get_pixmap()
    img_bytes = pix.tobytes("png")
    img = Image.open(io.BytesIO(img_bytes))

    img = img.convert("L")
    img = img.point(lambda x: 0 if x < 128 else 255, '1')

    texto = pytesseract.image_to_string(img, lang="por", config=custom_config)
    texto_normalizado = normalizar(texto)
    encontrou = [p for p in palavras_chave if normalizar(p) in texto_normalizado]

    return page_index, texto, encontrou

def processar_pdf(pdf_path, palavras_chave):
    doc = fitz.open(pdf_path)
    total_paginas = len(doc)
    paginas_relevantes = []
    log_detalhado = []
    texto_completo = []

    func = partial(processar_pagina, pdf_path=pdf_path, palavras_chave=palavras_chave)
    with ProcessPoolExecutor() as executor:
        resultados = list(tqdm(
            executor.map(func, range(total_paginas)),
            total=total_paginas,
            desc=f"Processando {os.path.basename(pdf_path)}"
        ))

    for page_index, texto, encontrou in resultados:
        texto_completo.append(f"Página {page_index+1}:\n{texto}\n{'-'*40}\n")
        if encontrou:
            paginas_relevantes.append(page_index)
            log_detalhado.append(f"Página {page_index+1}: encontrou {', '.join(encontrou)}")

    nome_base = os.path.splitext(os.path.basename(pdf_path))[0]
    with open(f".output/{nome_base}_texto.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(texto_completo))

    with open(f".output/{nome_base}_log.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(log_detalhado))

    if paginas_relevantes:
        reader = PdfReader(pdf_path)
        writer = PdfWriter()
        for i in paginas_relevantes:
            writer.add_page(reader.pages[i])
        with open(f".output/{nome_base}_filtrado.pdf", "wb") as f:
            writer.write(f)

    return paginas_relevantes, log_detalhado

# ==========================
# BLOCO PRINCIPAL
# ==========================
if __name__ == "__main__":
    pasta_data = ".data"
    pasta_output = ".output"
    os.makedirs(pasta_output, exist_ok=True)

    arquivos_pdf = [f for f in os.listdir(pasta_data) if f.lower().endswith(".pdf")]
    if not arquivos_pdf:
        print("⚠ Nenhum arquivo PDF encontrado na pasta .data")
    else:
        print("\nArquivos encontrados:")
        for idx, nome in enumerate(arquivos_pdf, start=1):
            print(f"{idx}. {nome}")

        palavras = input("\nDigite as palavras-chave separadas por vírgula: ").split(",")
        palavras = [p.strip() for p in palavras]

        for pdf in arquivos_pdf:
            pdf_path = os.path.join(pasta_data, pdf)
            paginas, log = processar_pdf(pdf_path, palavras)
            if paginas:
                print(f"✅ {pdf}: {len(paginas)} páginas filtradas. PDF gerado em .output")
            else:
                print(f"⚠ {pdf}: Nenhuma página encontrada.")