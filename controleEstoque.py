# controleEstoque.py
# Author: Francisco de Assis Martins - 5347388

# ====================================================
# Importação das Bibliotecas e Configurações Gerais
# ===================================================

from datetime import datetime, timezone, timedelta
import csv, os, sys

def clean():
    try:
        os.system('cls')
    except:
        print("\n" * 50)

def agora():
    return datetime.now(timezone(timedelta(hours=-3))).isoformat(sep=' ', timespec='seconds')

# ===============================
# CLASSE de LOG PARA EXTRAIR O OUTPUT
# ===============================

class Logger:
    def __init__(self, arquivo="log.txt"):
        self.terminal = sys.stdout  # mantém o terminal normal
        self.arquivo = open(arquivo, "a", encoding="utf-8")

    def write(self, mensagem):
        self.terminal.write(mensagem)       # exibe no terminal
        self.arquivo.write(mensagem)        # escreve no arquivo

    def flush(self):
        self.terminal.flush()
        self.arquivo.flush()

# Ativando o logger
sys.stdout = Logger()

# ===============================
# CLASSE PRODUTO
# ===============================

class Produto:
    ID = 1 # ID Inicial

    def __init__(self, nome, estoque_inicial=0):
        self.id = Produto.ID
        Produto.ID += 1
        self.nome = nome
        self.estoque = estoque_inicial

    def entrada(self, quantidade):
        if quantidade <= 0:
            raise ValueError("Quantidade de entrada deve ser maior que zero.")
        self.estoque += quantidade

    def saida(self, quantidade):
        if quantidade <= 0:
            raise ValueError("Quantidade de saída deve ser maior que zero.")
        if self.estoque < quantidade:
            raise ValueError(f"Estoque insuficiente ({self.estoque} disponível).")
        self.estoque -= quantidade

    def __str__(self):
        return f"ID: {self.id} | Nome: {self.nome} | Estoque: {self.estoque}"


# ===============================
# CLASSE MOVIMENTO
# ===============================

class Movimento:
    def __init__(self, produto, quantidade, tipo, responsavel, data_hora=None):
        self.produto_id = produto.id
        self.produto_nome = produto.nome
        self.quantidade = quantidade
        self.tipo = tipo  # 'entrada' ou 'saida'
        self.responsavel = responsavel
        self.data_hora = data_hora

    def convertToDict(self):
        return {
            "produto_id": self.produto_id,
            "produto_nome": self.produto_nome,
            "quantidade": self.quantidade,
            "tipo": self.tipo,
            "responsavel": self.responsavel,
            "data_hora": self.data_hora
        }

    def __str__(self):
        return f"[{self.data_hora}] {self.tipo.upper()} - {self.produto_nome} ({self.quantidade}) por {self.responsavel}"


# ===============================
# REPOSITÓRIO DE DADOS EM MEMÓRIA
# ===============================

class Estoque:
    def __init__(self):
        self.produtos = {}
        self.movimentos = []

    #Funções de Produto
    def criarProduto(self, nome, estoque_inicial=0):
        produto = Produto(nome, estoque_inicial)
        self.produtos[produto.id] = produto
        return produto

    def lerProdutos(self):
        print("\n== Produtos cadastrados ==")
        for p in self.produtos.values():
            print(p)
        if not self.produtos:
            print("(Nenhum produto cadastrado)")
        print("\n")

    def _get_produto(self, produto_id):
        if produto_id not in self.produtos:
            raise ValueError("Produto não encontrado.")
        return self.produtos[produto_id]

    #Funções de Movimentos
    def lerMovimentos(self):
        print("\n== Histórico de Movimentações ==")
        for m in self.movimentos:
            print(m)
        if not self.movimentos:
            print("(Nenhuma movimentação registrada)")

    def exportarMovimentos(self, path='movimentacoes.csv'):
        if not self.movimentos:
            print("Nenhuma movimentação para exportar.")
            return
        with open(path, mode='w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=self.movimentos[0].convertToDict().keys())
            writer.writeheader()
            for m in self.movimentos:
                writer.writerow(m.convertToDict())
        print(f"Histórico de movimentações exportados em:\n{path}\n")

    #Funções de Estoque
    def registrarEntrada(self, produto_id, quantidade, responsavel):
        produto = self._get_produto(produto_id)
        produto.entrada(quantidade)
        movimento = Movimento(produto, quantidade, 'entrada', responsavel, agora())
        self.movimentos.append(movimento)
        print(f"Entrada registrada: {quantidade} '{produto.nome}'s. Estoque atual de {produto.nome}: {produto.estoque} unidades")

    def registrarSaida(self, produto_id, quantidade, responsavel):
        produto = self._get_produto(produto_id)
        produto.saida(quantidade)
        movimento = Movimento(produto, quantidade, 'saida', responsavel, agora())
        self.movimentos.append(movimento)
        print(f"Saída registrada: {quantidade} '{produto.nome}'s. Estoque atual de {produto.nome}: {produto.estoque} unidades")

# ===============================
# MAIN
# ===============================

def main():
    #Instancia Estoque
    estoque = Estoque()

    # Produtos iniciais para exemplo
    estoque.criarProduto("Parafuso", 150)
    estoque.criarProduto("Porca", 300)
    estoque.criarProduto("Rebite", 220)

    #Menu
    while True:
        print("\n=== Sistema de Controle de Estoque ===")
        print("1 - Criar produto")
        print("2 - Listar produtos")
        print("3 - Registrar entrada")
        print("4 - Registrar saída")
        print("5 - Listar movimentações")
        print("6 - Exportar movimentações")
        print("0 - Sair")
        opc = input("Escolha uma opção: ").strip()

        try:
            clean()
            print(f"Opção Selecionada: ",opc)
            if opc == '1':
                estoque.lerProdutos()
                nome = input("Nome do Produto: ").strip()
                qtd = int(input("Estoque Inicial: "))
                estoque.criarProduto(nome,qtd)
            elif opc == '2':
                estoque.lerProdutos()
            elif opc == '3':
                estoque.lerProdutos()
                pid = int(input("ID do produto: "))
                qtd = int(input("Quantidade recebida: "))
                resp = input("Responsável: ").strip() or "Desconhecido"
                estoque.registrarEntrada(pid, qtd, resp)
            elif opc == '4':
                estoque.lerProdutos()
                pid = int(input("ID do produto: "))
                qtd = int(input("Quantidade retirada: "))
                resp = input("Responsável: ").strip() or "Desconhecido"
                estoque.registrarSaida(pid, qtd, resp)
            elif opc == '5':
                estoque.lerMovimentos()
            elif opc == '6':
                path = input("Caminho do CSV (ENTER = movimentacoes.csv): ").strip() or 'movimentacoes.csv'
                estoque.exportarMovimentos(path)
            elif opc == '0':
                if estoque.movimentos:
                    if input("Deseja exportar movimentações antes de sair? (s/N): ").lower() == 's':
                        estoque.exportarMovimentos()
                print("Encerrando o sistema...")
                break
            else:
                print("Opção inválida.")
        except Exception as e:
            print("Erro:", e)


# ===============================
# EXECUÇÃO
# ===============================
if __name__ == '__main__':
    main()
