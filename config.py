from pathlib import Path

# Diretório raiz do projeto
BASE_DIR = Path(__file__).parent

# Pasta de dados
DATA_DIR = BASE_DIR / "data"

# Pasta do banco
DATABASE_DIR = BASE_DIR / "database"

# Caminho do banco SQLite
DB_PATH = DATABASE_DIR / "lotolab.db"