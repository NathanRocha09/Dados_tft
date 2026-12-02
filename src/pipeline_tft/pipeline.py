"""Junta as etapas: extract -> salva bruto -> transform -> load."""

import logging
from datetime import UTC, datetime

import pandas as pd

from pipeline_tft import config
from pipeline_tft.extract import fetch_league, save_raw
from pipeline_tft.load import save_to_db
from pipeline_tft.transform import league_to_dataframe

logger = logging.getLogger(__name__)


def run(tier: str = "challenger", load: bool = True) -> pd.DataFrame:
    extracted_at = datetime.now(UTC)
    logger.info("Buscando liga %s (%s)", tier, config.RIOT_PLATFORM)

    data = fetch_league(tier, config.RIOT_API_KEY, config.RIOT_PLATFORM)
    save_raw(data, config.RAW_DIR, tier, extracted_at)

    df = league_to_dataframe(data, extracted_at)
    logger.info("%d jogadores processados", len(df))

    if load:
        save_to_db(df, config.DATABASE_URL)
    return df
