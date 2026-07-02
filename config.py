"""
Configuración del servidor de portero
"""
import os

# SERVIDOR TCP
SERVER_HOST = '0.0.0.0'  # Escucha en todas las interfaces
SERVER_PORT = 8081
MAX_CONNECTIONS = 10
BUFFER_SIZE = 4096
SOCKET_TIMEOUT = 300  # 5 minutos

# BASE DE DATOS
DB_PATH = os.path.join(os.path.dirname(__file__), 'portero_spa.db')

# LOGGING
LOG_DIR = os.path.join(os.path.dirname(__file__), 'logs')
RAW_LOG_DIR = os.path.join(LOG_DIR, 'raw')
SESSION_LOG_DIR = os.path.join(LOG_DIR, 'sessions')
LOG_LEVEL = 'INFO'

# API REST (para otros backends)
API_HOST = '0.0.0.0'
API_PORT = 5000
API_KEY = os.environ.get('PORTERO_API_KEY', 'portero-dev-key-change-me')
WEBHOOK_URL = os.environ.get('PORTERO_WEBHOOK_URL', '')  # ej: https://tu-backend.com/webhooks/portero
WEBHOOK_SECRET = os.environ.get('PORTERO_WEBHOOK_SECRET', '')

# COLORES PARA TERMINAL
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
