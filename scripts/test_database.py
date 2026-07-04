from database.database import initialize_database

print("Inicializando banco...")

resultado = initialize_database()

if resultado:
    print("✅ Banco criado com sucesso!")
else:
    print("❌ Erro ao criar banco.")