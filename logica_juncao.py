import os
from pathlib import Path
from pypdf import PdfWriter

def unir_lista_pdfs(lista_caminhos, nome_arquivo_final="resultado_unido.pdf"):

    if not lista_caminhos:
        return None

    caminho_downloads = str(Path.home() / "Downloads")
    caminho_final = os.path.join(caminho_downloads, nome_arquivo_final)

    escritor = PdfWriter()

    for pdf in lista_caminhos:
        escritor.append(pdf)

    with open(caminho_final, "wb") as arquivo_saida:
        escritor.write(arquivo_saida)

    return caminho_final