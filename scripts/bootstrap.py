from pathlib import Path

PROJECT_DIRS = [
    "app/core",
    "app/dashboard",
    "app/analytics",
    "app/backtest",
    "app/portfolio",
    "app/strategies",
    "app/infrastructure",
    "app/shared",
]

for directory in PROJECT_DIRS:
    path = Path(directory)
    path.mkdir(parents=True, exist_ok=True)
    print(f"✔ Criado: {directory}")

print("\nLotoLab inicializado com sucesso!")