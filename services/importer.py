import pandas as pd


def read_lotofacil_excel(uploaded_file):
    """
    Recebe o arquivo enviado pelo Streamlit
    e devolve um DataFrame.
    """

    df = pd.read_excel(uploaded_file)

    return df