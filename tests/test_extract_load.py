from unittest.mock import MagicMock, patch

import pandas as pd
import pytest

from pipeline_tft.extract import extracted_at_from_name, fetch_league, latest_raw, save_raw
from pipeline_tft.load import save_to_db
from pipeline_tft.transform import league_to_dataframe


def test_fetch_league_chama_url_certa(league_payload):
    response = MagicMock()
    response.json.return_value = league_payload
    with patch("pipeline_tft.extract.requests.get", return_value=response) as get:
        data = fetch_league("challenger", api_key="chave-teste")

    assert data == league_payload
    assert get.call_args.args[0] == "https://br1.api.riotgames.com/tft/league/v1/challenger"
    assert get.call_args.kwargs["headers"] == {"X-Riot-Token": "chave-teste"}


def test_fetch_league_sem_chave_falha():
    with pytest.raises(ValueError, match="RIOT_API_KEY"):
        fetch_league("challenger", api_key="")


def test_save_e_latest_raw(tmp_path, league_payload, extracted_at):
    path = save_raw(league_payload, tmp_path, "challenger", extracted_at)

    assert latest_raw(tmp_path, "challenger") == path
    assert extracted_at_from_name(path) == extracted_at


def test_save_to_db_acumula_historico(tmp_path, league_payload, extracted_at):
    url = f"sqlite:///{tmp_path / 'test.db'}"
    df = league_to_dataframe(league_payload, extracted_at)

    save_to_db(df, url)
    save_to_db(df, url)

    total = pd.read_sql("SELECT COUNT(*) AS n FROM league_entries", url)["n"].iloc[0]
    assert total == 6
