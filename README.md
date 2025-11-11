# 📄 Extrator de Páginas de PDF com OCR

  ## O que é este produto?
  Este projeto é uma ferramenta para extrair páginas específicas de PDFs escaneados que contenham palavras-chave definidas pelo usuário, utilizando OCR (Reconhecimento Óptico de Caracteres) com Tesseract.
  
  ## Ele foi desenvolvido para:
    Automatizar a busca de informações em documentos digitalizados.
    Gerar um novo PDF filtrado com apenas as páginas relevantes.
    Criar logs detalhados e salvar texto extraído para auditoria.

  Ideal para órgãos públicos, empresas ou qualquer cenário onde seja necessário localizar informações específicas em grandes volumes de documentos.

  ## Principais Funcionalidades
    ✔ Processa múltiplos PDFs de uma vez.
    ✔ Usa OCR avançado com Tesseract (modo LSTM + PSM otimizado).
    ✔ Multiprocessamento para acelerar análise de PDFs grandes.
    ✔ Barra de progresso (tqdm) para acompanhar execução.
    ✔ Pré-processamento de imagem (tons de cinza + binarização) para melhorar precisão.
    ✔ Normalização (remove acentos e ignora maiúsculas/minúsculas).

  ## Salva:
    PDF filtrado com páginas relevantes.
    Texto extraído (.txt) para auditoria.
    Log detalhado com páginas e palavras encontradas.


  # Estrutura do Projeto

    📂 projeto-extrator-pdf-ocr/
    ├── main.py                # Script principal
    ├── requirements.txt       # Dependências do projeto
    ├── README.md              # Documentação do projeto
    ├── 📂 .data/              # Pasta para PDFs de entrada
    └── 📂 .output/            # Pasta para saída (PDF filtrado, logs, texto extraído)

  # Dependências
    Python 3.8+

    Bibliotecas:
      "pip install pytesseract PyMuPDF Pillow PyPDF2 tqdm"
  
    Tesseract OCR instalado no sistema:

      https://github.com/UB-Mannheim/tesseract/wiki
      Linux: sudo apt install tesseract-ocr
      Mac: brew install tesseract

      Após instalar, configure no main.py:
        "TESSERACT_PATH = r"C:\Users\SEU_USUARIO\AppData\Local\Programs\Tesseract-OCR\tesseract.exe"
        "TESSDATA_PATH = r"C:\Users\SEU_USUARIO\AppData\Local\Programs\Tesseract-OCR\tessdata"

  # Como usar

      1. Coloque seus PDFs na pasta .data/.
      2. Execute:
        "python main.py"

      3. Digite as palavras-chave separadas por vírgula:
        "RG,CNH,RPPS,Certidão por tempo de serviço"
      
      4. O script irá:

          Converter cada página em imagem.
          Rodar OCR para extrair texto.
          Filtrar páginas que contêm as palavras-chave.
          
          Gerar:
          
          PDF filtrado em .output/.
          Log detalhado (.txt).
          Texto completo extraído (.txt).

  ## Exemplo de saída no terminal
      Arquivos encontrados:
      1. contrato_2024.pdf
      2. regulamento_rpps.pdf

      Digite as palavras-chave separadas por vírgula: RPPS,Certidão

      Processando contrato_2024.pdf: 100%|████████████████████████████████████████| 45/45 [00:12<00:00, 3.75it/s]
      ✅ contrato_2024.pdf: 3 páginas filtradas. PDF gerado em .output
      📄 Log salvo em: .output/contrato_2024_log.txt

  ## 📤 Desenvolvedor
    Lucas Alves Gouveia | 
    Diretor Técnico de Divisão | 
    IPREM-SP

  ## Atualização README.md
    Data da última atualização: 11/11/2025





    

