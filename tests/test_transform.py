import pandas as pd

from pipeline_tft.transform import COLUMNS, league_to_dataframe


def test_colunas_e_ordem(league_payload, extracted_at):
    df = league_to_dataframe(league_payload, extracted_at)

    assert list(df.columns) == COLUMNS
    # Ordenado por PDL, do maior para o menor
    assert df["puuid"].tolist() == ["puuid-b", "puuid-a", "puuid-c"]
    assert (df["tier"] == "CHALLENGER").all()


def test_metricas_calculadas(league_payload, extracted_at):
    df = league_to_dataframe(league_payload, extracted_at).set_index("puuid")

    assert df.loc["puuid-a", "games"] == 100
    assert df.loc["puuid-a", "win_rate"] == 0.4
    assert pd.isna(df.loc["puuid-c", "win_rate"])  # 0 partidas: sem divisão por zero


def test_lista_vazia_mantem_colunas(extracted_at):
    df = league_to_dataframe({"tier": "CHALLENGER", "entries": []}, extracted_at)
    assert df.empty
    assert list(df.columns) == COLUMNS


def test_remove_duplicados(league_payload, extracted_at):
    league_payload["entries"].append(dict(league_payload["entries"][0]))
    df = league_to_dataframe(league_payload, extracted_at)
    assert df["puuid"].is_unique
