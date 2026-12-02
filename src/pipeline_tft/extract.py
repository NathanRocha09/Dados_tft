"""Extract: busca a liga na Riot API e salva o JSON bruto em data/raw/."""

import json
import logging
from datetime import datetime
from pathlib import Path

import requests

logger = logging.getLogger(__name__)

TIERS = ("challenger", "grandmaster", "master")


def fetch_league(tier: str, api_key: str, platform: str = "br1") -> dict:
    """Retorna a liga do tier, com a lista de jogadores em `entries`."""
    if tier not in TIERS:
        raise ValueError(f"Tier inválido: {tier}. Use um de {TIERS}")
    if not api_key:
        raise ValueError("RIOT_API_KEY não definida. Copie .env.example para .env e preencha.")

    url = f"https://{platform}.api.riotgames.com/tft/league/v1/{tier}"
    response = requests.get(url, headers={"X-Riot-Token": api_key}, timeout=10)
    # Verifica o status ANTES de ler o corpo: erros da API podem não ser JSON
    response.raise_for_status()

    data = response.json()
    if not data.get("entries"):
        logger.warning("A liga %s veio sem jogadores", tier)
    return data


def save_raw(data: dict, raw_dir: Path, tier: str, extracted_at: datetime) -> Path:
    """Salva como league_<tier>_<YYYYmmddTHHMMSSZ>.json e retorna o caminho."""
    raw_dir.mkdir(parents=True, exist_ok=True)
    path = raw_dir / f"league_{tier}_{extracted_at:%Y%m%dT%H%M%SZ}.json"
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    logger.info("JSON bruto salvo em %s", path)
    return path


def latest_raw(raw_dir: Path, tier: str) -> Path | None:
    """Arquivo bruto mais recente do tier (o timestamp no nome ordena por data)."""
    files = sorted(raw_dir.glob(f"league_{tier}_*.json"))
    return files[-1] if files else None


def extracted_at_from_name(path: Path) -> datetime:
    return datetime.strptime(path.stem.rsplit("_", 1)[-1] + "+0000", "%Y%m%dT%H%M%SZ%z")
