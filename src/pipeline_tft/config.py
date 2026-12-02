"""Configuração lida do arquivo .env (veja .env.example)."""

import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data"
RAW_DIR = DATA_DIR / "raw"

load_dotenv(ROOT / ".env")

RIOT_API_KEY = os.getenv("RIOT_API_KEY", "")
RIOT_PLATFORM = os.getenv("RIOT_PLATFORM", "br1")
# SQLite: um arquivo local, sem servidor e sem instalação extra
DATABASE_URL = os.getenv("DATABASE_URL", f"sqlite:///{DATA_DIR / 'tft.db'}")
