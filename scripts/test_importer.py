from services.importer import read_lotofacil_excel

arquivo = "Lotofácil.xlsx"

df = read_lotofacil_excel(arquivo)

print(df.head())

print()

print(f"Total de concursos encontrados: {len(df)}")