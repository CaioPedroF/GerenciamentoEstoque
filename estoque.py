import pandas as pd
import os

# Arquivos base
if not os.path.exists("compras.csv"):
    pd.DataFrame(columns=["item", "descricao", "valor", "quantidade", "total"]).to_csv("compras.csv", index=False)
if not os.path.exists("vendas.csv"):
    pd.DataFrame(columns=["item", "descricao", "valor", "quantidade", "total"]).to_csv("vendas.csv", index=False)

def registrar_compra():
    item = input("Item comprado: ")
    descricao = input("Descrição: ")
    valor = float(input("Valor de compra: "))
    quantidade = int(input("Quantidade: "))
    total = valor * quantidade

    df = pd.read_csv("compras.csv")
    df.loc[len(df)] = [item, descricao, valor, quantidade, total]
    df.to_csv("compras.csv", index=False)
    print("\n✔ Compra registrada com sucesso!\n")

def registrar_venda():
    item = input("Item vendido: ")
    descricao = input("Descrição: ")
    valor = float(input("Valor de venda: "))
    quantidade = int(input("Quantidade: "))
    total = valor * quantidade

    df = pd.read_csv("vendas.csv")
    df.loc[len(df)] = [item, descricao, valor, quantidade, total]
    df.to_csv("vendas.csv", index=False)
    print("\n💰 Venda registrada com sucesso!\n")

def relatorio():
    compras = pd.read_csv("compras.csv")
    vendas = pd.read_csv("vendas.csv")

    print("\n--- 📦 ESTOQUE ATUAL ---")
    estoque = compras.groupby("item")["quantidade"].sum() - vendas.groupby("item")["quantidade"].sum()
    print(estoque.fillna(0))

    print("\n--- 🔥 ITENS QUE MAIS VENDEM ---")
    ranking = vendas.groupby("item")["quantidade"].sum().sort_values(ascending=False)
    print(ranking)

    lucro = vendas["total"].sum() - compras["total"].sum()
    print(f"\n💸 Lucro aproximado: R$ {lucro:.2f}\n")

def menu():
    while True:
        print("\n===== SISTEMA DE ESTOQUE =====")
        print("1 - Registrar Compra")
        print("2 - Registrar Venda")
        print("3 - Relatório e Desempenho")
        print("4 - Sair")
        opc = input("Escolha: ")

        if opc == "1":
            registrar_compra()
        elif opc == "2":
            registrar_venda()
        elif opc == "3":
            relatorio()
        elif opc == "4":
            print("Encerrando...")
            break
        else:
            print("Opção inválida!")

menu()
