## Adicionar Marcadores e Rótulos de Página em PDF usando Python

A ideia deste projeto nasceu da necessidade de atender um cliente que desejava adicionar marcadores (bookmarks) ao seu E-Book, originalmente em formato PDF.
Para isso, foi utilizado Python 3 junto com a biblioteca pypdf, que permite manipular PDFs, criar marcadores, ajustar numeração e inserir labels de páginas.

Além disso, o script carrega as informações dos marcadores a partir de um arquivo JSON, o que facilita a organização das seções e capítulos.



📂 Estrutura do projeto
```bash
seu_projeto/
│
├── codigo.py
├── vet.pdf (arquivo de entrada)
├── marcadores.json
└── livro_farmacologia_com_marcadores.pdf  (gerado pelo script)
```
OBS: vet.pdf não foi enviado, por ser o arquivo do cliente
<br></br>


🛠️ Como Configurar o Ambiente Virtual
1️⃣ Criar o ambiente virtual

```bash
python3 -m venv venv
```

2️⃣ Ativar o ambiente

```bash
source venv/bin/activate
```

3️⃣ Instalar dependências

```bash
pip install pypdf
```
<br></br>
▶️ Como Executar o Script

Com o ambiente virtual ativado:
```bash
python3 codigo.py
```
<br></br>
🧩 Dicas Importantes

Verifique se as páginas no JSON correspondem ao PDF original do sumario.

Em PRE_OFFSET_PAGINAS = 24, ajuste conforme o número de páginas preliminares do seu livro(no meu caso a sessão 1 começou na pagina 25).

Caso veja índices fora do limite, revise as páginas no JSON.

📄 Licença

Este projeto é livre para uso pessoal, estudo ou modificação.
