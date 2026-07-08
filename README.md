# Python powerUp 🐍🤖
 
Bot de automação simples desenvolvido em Python, criado como parte dos estudos do curso de Python. O bot automatiza a abertura do navegador, login em uma plataforma web e a leitura de dados de uma planilha CSV para processamento.
 
## 📋 Funcionalidades
 
- Abre o Google Chrome automaticamente
- Acessa uma página de login pré-definida
- Preenche e-mail e senha automaticamente
- Realiza login na plataforma
- Lê os dados de um arquivo `produtos.csv` com a biblioteca `pandas`
- Para cada produto da planilha, preenche automaticamente um formulário web com:
  - Código
  - Marca
  - Tipo
  - Categoria
  - Preço unitário
  - Custo
  - Observação (opcional)
- Envia o formulário e rola a página para o próximo cadastro, repetindo o processo até percorrer todos os produtos do CSV
## 🛠️ Tecnologias utilizadas
 
- **Python 3**
- [`pyautogui`](https://pyautogui.readthedocs.io/) — automação de mouse e teclado
- [`pandas`](https://pandas.pydata.org/) — leitura e manipulação de dados tabulares
- `time` — controle de pausas entre ações
## 📦 Pré-requisitos
 
- Python 3.10 ou superior instalado
- Bibliotecas do projeto (veja abaixo como instalar)
## ⚙️ Instalação
 
Clone o repositório:
 
```bash
git clone https://github.com/Biels2w/python-powerup.git
cd python-powerup
```
 
Instale as dependências:
 
```bash
pip install pyautogui pandas
```
 
> Dica: se você já tiver um `requirements.txt`, pode gerar um automaticamente com `pip freeze > requirements.txt` e instalar tudo com `pip install -r requirements.txt`.
 
## 📄 Formato do `produtos.csv`
 
O arquivo CSV precisa conter as seguintes colunas:
 
| coluna | descrição |
|---|---|
| `codigo` | código do produto |
| `marca` | marca do produto |
| `tipo` | tipo do produto |
| `categoria` | categoria do produto |
| `preco_unitario` | preço unitário |
| `custo` | custo do produto |
| `obs` | observações (opcional) |
 
## ▶️ Como usar
 
1. Certifique-se de que o arquivo `produtos.csv` está na mesma pasta do script
2. Execute o script principal:
```bash
python codigo.py
```
 
3. **Não mexa no mouse ou teclado** enquanto o bot estiver rodando, já que ele controla a tela diretamente via coordenadas de clique.
## ⚠️ Avisos importantes
 
- Este projeto foi feito **para fins de estudo**, simulando automação de login e leitura de dados.
- As coordenadas de clique (`x`, `y`) são fixas — se a resolução da tela ou o layout da página mudarem, pode ser necessário ajustá-las.
- Evite subir credenciais reais (e-mail/senha) direto no código. O ideal é usar variáveis de ambiente (arquivo `.env`) para informações sensíveis.
## 📁 Estrutura do projeto
 
```
python-powerup/
├── codigo.py        # Script principal do bot
├── auxiliar.py      # Funções auxiliares
├── produtos.csv     # Base de dados utilizada pelo bot
└── README.md
```
 
## 👤 Autor
 
Desenvolvido por [Gabriel](https://github.com/Biels2w) como parte dos estudos em Python.
