import streamlit as st
import pandas as pd
from database.database import save_concursos, count_concursos

st.set_page_config(
    page_title="LotoLab",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ------------------------
# SIDEBAR
# ------------------------

st.sidebar.image("https://img.icons8.com/color/96/target.png", width=80)

st.sidebar.title("LotoLab")

st.sidebar.markdown("---")

st.sidebar.markdown("## 🏠 Dashboard")

st.sidebar.markdown("## Módulos")

st.sidebar.button("📥 Importar Concursos")

st.sidebar.button("📊 Estatísticas")

st.sidebar.button("🧪 Backtests")

st.sidebar.button("🎯 Estratégias")

st.sidebar.button("💼 Carteiras")

st.sidebar.button("⚙ Configurações")

st.sidebar.markdown("---")

st.sidebar.success("Versão 0.1.0")

# ------------------------
# MAIN
# ------------------------

st.title("🎯 LotoLab")

st.caption("Laboratório Estatístico para Pesquisa da Lotofácil")

st.divider()
# ==========================================
# IMPORTAÇÃO DO HISTÓRICO
# ==========================================

st.subheader("📥 Importação do Histórico")

uploaded_file = st.file_uploader(
    "Selecione o arquivo oficial da Lotofácil (.xlsx)",
    type=["xlsx"]
)

if uploaded_file is not None:

    st.success(f"Arquivo selecionado: {uploaded_file.name}")

    df = pd.read_excel(uploaded_file)

    st.info(f"📊 {len(df)} concursos encontrados.")

    st.dataframe(df.head())

    if st.button("🚀 Importar para o Banco de Dados"):

        try:

            save_concursos(df)

            st.success("✅ Importação concluída com sucesso!")

            st.success(f"{count_concursos()} concursos gravados no banco.")

        except Exception as e:

            st.error(f"Erro durante a importação: {e}")
c1, c2, c3 = st.columns(3)

c1.metric("Concursos", count_concursos())
c2.metric("Estratégias", "0")
c3.metric("Backtests", "0")

if count_concursos() == 0:
    st.info("Nenhum concurso foi importado ainda.")
else:
    st.success(f"Banco de dados atualizado com {count_concursos()} concursos.")

st.header("Próximos passos")

st.checkbox("Criar banco SQLite")

st.checkbox("Importar histórico")

st.checkbox("Gerar estatísticas")

st.checkbox("Criar primeiro backtest")

st.checkbox("Construir Modelo 8.0")

st.divider()

st.write("Projeto desenvolvido por Assis Castro")