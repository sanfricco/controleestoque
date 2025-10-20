# Sistema de Controle de Estoque

Este projeto é uma versão **compacta e orientada a objetos** de um sistema de controle de estoque, proposta pela disciplina de Engenharia de Software do curso de Engenharia de Computação do Centro Universitário Internacional UNINTER.  

Neste projeto, foi implementado um sistema de controle de estoque que permite **registrar entradas e saídas de produtos**, validando o estoque atual e mantendo um **histórico de movimentações** com **exportação em CSV**.

---
## Funcionalidades
✅ Cadastro de produtos  
✅ Registro de **entradas** e **saídas** 
✅ **Histórico completo de movimentações**  
✅ **Exportação em CSV**
✅ Serviço CLI
✅ Código **orientado a objetos**

---
## Estrutura

| Classe | Responsabilidade                                                                  |
|--------|-----------------------------------------------------------------------------------|
| `Produto` | Representa um item no estoque (id, nome, quantidade) |
| `Movimento` | Representa uma movimentação de entrada ou saída de um produto                     |
| `Estoque` | Controla os produtos e movimentações, além de exportar os dados em CSV            |

---
## Como executar

### ► Requisitos
- Python **3.8+**

### ► Execução
Baixe o arquivo `controle_estoque` e execute:

```bash
python controle_estoque_onefile.py
```
## Estrutura de Dados

Durante a execução, o sistema mantém os dados **apenas em memória**, sem banco de dados:

- **Produtos**: armazenados em um dicionário com os campos:
  - `id` → identificador do produto  
  - `nome` → nome do produto  
  - `estoque` → quantidade disponível  

- **Movimentações**: registradas em uma lista de objetos `Movimento`, contendo:
  - `produto_id` → ID do produto movimentado  
  - `produto_nome` → nome do produto  
  - `quantidade` → quantidade de entrada ou saída  
  - `tipo` → `"entrada"` ou `"saida"`  
  - `responsavel` → pessoa responsável pela movimentação  
  - `data_hora` → data e hora da movimentação  

Quando exportadas, as movimentações são salvas em **CSV** (default:`movimentacoes.csv`) com as colunas:
```
produto_id, produto_nome, quantidade, tipo, responsavel, data_hora
```
---

## 👨‍💻 Autor

**Francisco de Assis Martins - 5347388**

---