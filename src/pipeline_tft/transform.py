"""Transform: converte o JSON da liga em uma tabela com uma linha por jogador."""

from datetime import datetime

import pandas as pd

# Nome na API (camelCase) -> nome da coluna (snake_case)
RENAME = {
    "puuid": "puuid",
    "rank": "rank",
    "leaguePoints": "league_points",
    "wins": "wins",
    "losses": "losses",
    "veteran": "veteran",
    "inactive": "inactive",
    "freshBlood": "fresh_blood",
    "hotStreak": "hot_streak",
}

COLUMNS = ["extracted_at", "tier", *RENAME.values(), "games", "win_rate"]


def league_to_dataframe(data: dict, extracted_at: datetime) -> pd.DataFrame:
    df = pd.DataFrame(data.get("entries") or []).rename(columns=RENAME)

    # Garante todas as colunas mesmo se a lista vier vazia ou faltar algum campo
    for col in RENAME.values():
        if col not in df.columns:
            df[col] = pd.NA

    df["extracted_at"] = pd.Timestamp(extracted_at)
    df["tier"] = data.get("tier")
    df["games"] = df["wins"] + df["losses"]
    # Quem não jogou fica com win_rate vazio, em vez de dividir por zero
    df["win_rate"] = (df["wins"] / df["games"].where(df["games"] > 0)).round(4)

    return (
        df[COLUMNS]
        .drop_duplicates(subset="puuid")
        .sort_values("league_points", ascending=False, ignore_index=True)
    )
