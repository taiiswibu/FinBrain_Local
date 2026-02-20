import os

# Đường dẫn thư mục gốc
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Cấu hình đường dẫn dữ liệu
DATA_DIR = os.path.join(BASE_DIR, 'data', 'raw')
DATA_FILE_PATH = os.path.join(DATA_DIR, 'finance_data.csv')

# Cấu hình AI
OLLAMA_BASE_URL = "http://localhost:11434/v1"
DEFAULT_MODEL = "llama3"  # Hoặc "mistral"

# Cấu hình giao diện
PAGE_TITLE = "FinBrain - Private Financial Analyst"
PAGE_ICON = "📈"