# pipeline-tft-neith

Projeto de estudo de engenharia de dados: um pipeline **ETL** que busca as ligas ranqueadas de **Teamfight Tactics** na [Riot API](https://developer.riotgames.com) e grava em um banco **SQLite** local. Tudo é gratuito e roda só no seu computador.

```
Riot API ──extract──▶ data/raw/*.json ──transform──▶ tabela (pandas) ──load──▶ data/tft.db
```

## Estrutura

```
├── src/pipeline_tft/
│   ├── config.py       # lê o .env
│   ├── extract.py      # chama a API e salva o JSON bruto
│   ├── transform.py    # JSON -> DataFrame (colunas, tipos, win_rate)
│   ├── load.py         # grava no SQLite
│   ├── pipeline.py     # junta as 3 etapas
│   └── __main__.py     # comando `pipeline-tft`
├── tests/              # pytest (não usa internet)
├── notebooks/          # análises
└── data/               # raw/*.json e tft.db (fora do git)
```

## Como usar

```powershell
uv sync                          # cria o .venv com tudo instalado
Copy-Item .env.example .env      # cole sua RIOT_API_KEY no .env
uv run pipeline-tft              # busca challenger e grava no banco
uv run pipeline-tft --tier challenger grandmaster
uv run pipeline-tft --no-load    # só baixa o JSON, sem gravar no banco
```

Cada execução **acrescenta** um snapshot na tabela `league_entries` (coluna `extracted_at`). Assim você acompanha a evolução dos jogadores ao longo do tempo.

## Testes e lint

```powershell
uv run pytest
uv run ruff check .
```

No VS Code, selecione o kernel `.venv` para rodar o notebook.
