# Mini-Sistema Desktop (Tkinter) - Cadastro de Empresas, Produtos e Pedido de Venda

**Resumo**: Projeto desktop em Python com Tkinter para cadastrar empresas (CPF/CNPJ), importar produtos de Excel, criar pedidos de venda, preencher endereço por CEP via BrasilAPI e salvar dados localmente em JSON.

## Como executar

1. Crie e ative um ambiente virtual (recomendado).
2. `pip install -r requirements.txt`
3. `python -m app.main`

## Estrutura
- `app/` : código fonte
- `data/` : arquivos JSON gerados em tempo de execução
- `sample_files/` : planilha de exemplo de produtos
- `tests/` : pytest básicos

## Observações
- Ferramentas usadas: Tkinter, pandas, requests.
- Critérios mínimos implementados: CEP via BrasilAPI, CRUD empresas, importação de produtos, criação e persistência de pedidos, geração de comprovante HTML.

