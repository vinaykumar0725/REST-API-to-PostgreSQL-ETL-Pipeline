import os
from dotenv import load_dotenv

load_dotenv()

API_URL = os.getenv("API_URL", "https://fakestoreapi.com/products")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", "5432"))
DB_NAME = os.getenv("DB_NAME", "etl_db")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD", "postgres")
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
REPORT_PATH = os.getenv("REPORT_PATH", "reports/etl_report.txt")
LOG_PATH = os.getenv("LOG_PATH", "logs/etl_pipeline.log")
DATA_DIR = os.getenv("DATA_DIR", "data")
