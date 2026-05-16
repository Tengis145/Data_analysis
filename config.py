from pathlib import Path
import os
from dotenv import load_dotenv

load_dotenv()

ANALYSIS_FILE = Path(os.getenv("ANALYSIS_FILE", r"C:\Users\Dell\Downloads\50_analysis (2).xlsx"))
TIME_FILE = Path(os.getenv("TIME_FILE", r"C:\Users\Dell\Downloads\DATA_time (1) (1).xlsx"))
UPLOAD_FOLDER = Path(os.getenv("UPLOAD_FOLDER", r"C:\Users\Dell\Downloads"))
CACHE_TTL = int(os.getenv("CACHE_TTL", 300))
PORT = int(os.getenv("PORT", 5000))
DEBUG = os.getenv("DEBUG", "false").lower() == "true"
