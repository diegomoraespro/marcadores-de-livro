import json
from pypdf import PdfReader, PdfWriter
from pypdf.constants import PageLabelStyle
import os

# configurações de arquivos
NOME_PDF_ENTRADA = "vet.pdf" 
NOME_JSON_MARCADORES = "marcadores.json"
NOME_PDF_SAIDA = "livro_farmacologia_com_marcadores.pdf" 


# ajuste de offset para páginas preliminares
PRE_OFFSET_PAGINAS = 24 

# função principal
def adicionar_marcadores_e_rotulos():
    print(f"Iniciando a criação de marcadores para: {NOME_PDF_ENTRADA}")
    print(f"Pré-Offset de páginas preliminares aplicado: {PRE_OFFSET_PAGINAS} páginas.")

    # carregar o JSON
    try:
        with open(NOME_JSON_MARCADORES, 'r', encoding='utf-8') as f:
            dados_marcadores = json.load(f)
            marcadores = dados_marcadores.get('marcadores', [])
    except FileNotFoundError:
        print(f"Arquivo JSON '{NOME_JSON_MARCADORES}' não encontrado.")
        return
    except json.JSONDecodeError:
        print("Falha ao decodificar o JSON.")
        return

    # abrir o PDF de entrada e preparar o escritor
    try:
        reader = PdfReader(NOME_PDF_ENTRADA)
        writer = PdfWriter()
        
        for page in reader.pages:
            writer.add_page(page)

    except FileNotFoundError:
        print(f"Arquivo PDF '{NOME_PDF_ENTRADA}' não encontrado.")
        return
    except Exception as e:
        print(f"Erro ao manipular o PDF: {e}")
        return

    # adicionar marcadores
    contador_secoes = 0
    
    for secao in marcadores:
        titulo_secao = secao.get('titulo', 'Seção Sem Título')
        pagina_secao = secao.get('pagina', 1)
        capitulos = secao.get('capitulos', [])
        
        indice_pagina_secao = PRE_OFFSET_PAGINAS + (int(pagina_secao) - 1)

        if indice_pagina_secao < 0 or indice_pagina_secao >= len(reader.pages):
            print(f"⚠️ Aviso (Marcador): Índice da Seção '{titulo_secao}' fora dos limites.")
            continue

        secao_ref = writer.add_outline_item(
            title=titulo_secao,
            page_number=indice_pagina_secao,
            parent=None
        )
        contador_secoes += 1

        for capitulo in capitulos:
            titulo = capitulo.get('titulo', 'Capítulo Sem Título')
            pagina_capitulo = capitulo.get('pagina', 1)
            titulo_capitulo = titulo
            
            indice_capitulo = PRE_OFFSET_PAGINAS + (int(pagina_capitulo) - 1)

            if indice_capitulo < 0 or indice_capitulo >= len(reader.pages):
                print(f"Índice do Capítulo '{titulo_capitulo}' fora dos limites.")
                continue

            writer.add_outline_item(
                title=titulo_capitulo,
                page_number=indice_capitulo,
                parent=secao_ref
            )

    # Define que as primeiras 24 páginas (índice 0 a 23) usarão numeração romana (i, ii, iii...)
    # Define labels for the preliminary pages (0 .. PRE_OFFSET_PAGINAS-1) as lowercase roman
    writer.set_page_label(0, PRE_OFFSET_PAGINAS - 1, style=PageLabelStyle.LOWERCASE_ROMAN)
    
    # Define que A PARTIR da 25ª folha (índice 24), a contagem deve
    # reiniciar, usando números decimais (1, 2, 3...)
    # Define labels for the main content pages (PRE_OFFSET_PAGINAS .. end) as decimal starting at 1
    writer.set_page_label(PRE_OFFSET_PAGINAS, len(writer.pages) - 1, style=PageLabelStyle.DECIMAL, start=1)

    # 5. Salvar o novo arquivo PDF
    with open(NOME_PDF_SAIDA, "wb") as saida:
        writer.write(saida)

    print(f"Sucesso! {contador_secoes} Seções adicionadas.")
    print(f"Rótulos de página corrigidos (contagem reinicia na pág. 25).")
    print(f"O novo arquivo PDF foi salvo como: '{NOME_PDF_SAIDA}'")

# Executar a função
if __name__ == "__main__":
    adicionar_marcadores_e_rotulos()