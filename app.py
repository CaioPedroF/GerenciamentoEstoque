
import pandas as pd
import os
import streamlit as st
from PIL import Image

st.set_page_config(page_title="Gerenciamento de Estoque", layout="wide")

# Carregar a imagem
logo = Image.open("logo.jpeg")

# Criar topo com 3 colunas (logo na direta)
col1, col2, col3 = st.columns([6,1,1])
with col3:
    st.image(logo, width=300)






# ----------------------------
# 🔐 SISTEMA DE LOGIN SIMPLES
# ----------------------------

# Usuários permitidos (pode adicionar mais depois)
usuarios = {
    "admin": "1234",
    "caio": "senha123"
}

# Se não estiver logado, cria tela de login
if "logado" not in st.session_state:
    st.session_state.logado = False

if not st.session_state.logado:
    st.title("🔐 Login do Sistema de Estoque")

    usuario = st.text_input("Usuário")
    senha = st.text_input("Senha", type="password")

    if st.button("Entrar"):
        if usuario in usuarios and usuarios[usuario] == senha:
            st.session_state.logado = True
            st.success("Login realizado com sucesso! ✔")
            st.rerun()

        else:
            st.error("❌ Usuário ou senha incorretos.")

    st.stop()  # Impede o resto do app de carregar sem login



# Garantir que os arquivos existam
if not os.path.exists("compras.csv"):
    pd.DataFrame(columns=["item", "descricao", "valor", "quantidade", "total"]).to_csv("compras.csv", index=False)
if not os.path.exists("vendas.csv"):
    pd.DataFrame(columns=["item", "descricao", "valor", "quantidade", "total"]).to_csv("vendas.csv", index=False)

st.title("📦 Sistema de Gerenciamento de Estoque")
aba = st.sidebar.radio("Navegação", ["Registrar Compra", "Registrar Venda", "Relatórios","Deletar Item"])
st.sidebar.button("🚪 Sair", on_click=lambda: st.session_state.update({"logado": False}))


# --- ABA: REGISTRAR COMPRA ---
if aba == "Registrar Compra":
    st.header("🛒 Registrar Compra")
    item = st.text_input("Item")
    descricao = st.text_input("Descrição")
    valor = st.number_input("Valor de compra", min_value=0.0, format="%.2f")
    quantidade = st.number_input("Quantidade", min_value=1)

    if st.button("Salvar Compra"):
        total = valor * quantidade
        df = pd.read_csv("compras.csv")
        df.loc[len(df)] = [item, descricao, valor, quantidade, total]
        df.to_csv("compras.csv", index=False)
        st.success("✔ Compra registrada com sucesso!")

# --- ABA: REGISTRAR VENDA ---
# --- ABA: REGISTRAR VENDA ---
if aba == "Registrar Venda":
    st.header("💰 Registrar Venda")

    # Carregar itens já cadastrados
    compras = pd.read_csv("compras.csv")
    itens_cadastrados = compras["item"].unique().tolist()

    # Se não houver itens, avisar o usuário
    if len(itens_cadastrados) == 0:
        st.warning("⚠ Nenhum item encontrado! Cadastre algo na aba 'Registrar Compra' primeiro.")
    else:
        # Selecionar item já cadastrado
        item = st.selectbox("Selecione o item vendido", itens_cadastrados)

        # Opcional: preencher descrição automaticamente
        descricao_default = compras[compras["item"] == item]["descricao"].iloc[0]
        descricao = st.text_input("Descrição", value=descricao_default)

        valor = st.number_input("Valor de venda", min_value=0.0, format="%.2f")
        quantidade = st.number_input("Quantidade", min_value=1)

        if st.button("Salvar Venda"):
            total = valor * quantidade
            df = pd.read_csv("vendas.csv")
            df.loc[len(df)] = [item, descricao, valor, quantidade, total]
            df.to_csv("vendas.csv", index=False)
            st.success(f"💸 Venda do item '{item}' registrada com sucesso!")


# --- ABA: RELATÓRIOS ---
if aba == "Relatórios":
    st.header("📊 Relatórios e Desempenho")
    compras = pd.read_csv("compras.csv")
    vendas = pd.read_csv("vendas.csv")

    st.subheader("📦 Estoque Atual")
    estoque = compras.groupby("item")["quantidade"].sum() - vendas.groupby("item")["quantidade"].sum()
    st.table(estoque.fillna(0))

    st.subheader("🔥 Itens Mais Vendidos")
    ranking = vendas.groupby("item")["quantidade"].sum().sort_values(ascending=False)
    st.bar_chart(ranking)

    lucro = vendas["total"].sum() - compras["total"].sum()
    st.metric("💸 Lucro Aproximado", f"R$ {lucro:.2f}")


# --- ABA: DELETAR ITEM ---
if aba == "Deletar Item":
    st.header("🗑️ Deletar Item do Sistema")

    compras = pd.read_csv("compras.csv")
    vendas = pd.read_csv("vendas.csv")

    itens_cadastrados = compras["item"].unique().tolist()

    if len(itens_cadastrados) == 0:
        st.warning("⚠ Nenhum item cadastrado para deletar.")
    else:
        item_selecionado = st.selectbox("Selecione o item para deletar", itens_cadastrados)

        st.error(f"Você está prestes a remover o item: **{item_selecionado}**")
        confirmar = st.checkbox("Confirmo que quero deletar este item permanentemente")

        if confirmar and st.button("🗑️ Deletar Item"):
            # Remove de compras
            compras = compras[compras["item"] != item_selecionado]
            compras.to_csv("compras.csv", index=False)

            # Remove de vendas
            vendas = vendas[vendas["item"] != item_selecionado]
            vendas.to_csv("vendas.csv", index=False)

            st.success(f"✔ Item '{item_selecionado}' deletado com sucesso!")
            st.stop()  # Atualiza a tela e encerra execução


