# projeto-faculdade

**Resumo**

- **Descrição**: Repositório de exemplo usado em atividades da faculdade. Contém uma pequena função de soma, um script de execução e um teste unitário.
- **Status**: Projeto mínimo pronto para execução e testes locais.

**Pré-requisitos**

- **Python**: `Python 3.8+` (sugestão). Não há dependências externas listadas em `requirements.txt`.

**Instalação Rápida**

- **Criar ambiente virtual (opcional)**: `python -m venv .venv` e `source .venv/bin/activate`.
- **Instalar dependências** (se houver): `pip install -r requirements.txt`.

**Como Executar**

- **Executar o app principal**: `python app.py`.
  - Saída esperada:
    - `Aplicação rodando...`
    - `5 + 5 = 10`

**Testes**

- **Executar testes unitários** com o unittest embutido:
  - `python -m unittest` ou `python -m unittest test_app.py`
- O repositório contém `test_app.py` que verifica a função `calcular_soma` em `app.py`.

**Estrutura do Projeto**

- **`app.py`**: Função `calcular_soma(a, b)` e script de execução.
- **`test_app.py`**: Teste unitário usando `unittest`.
- **`requirements.txt`**: Lista de dependências (atualmente vazia).
- **`README.md`**: Este arquivo.
- **`LICENSE`**: Arquivo de licença do projeto.

**Contribuição**

- Pull requests são bem-vindos. Para pequenas mudanças: crie um branch, faça commits claros e abra um PR descrevendo a mudança.

**Contato / Autor**

- Projeto criado como exemplo para atividades acadêmicas.

**Licença**

- Ver o arquivo `LICENSE` para detalhes sobre a licença do projeto.
