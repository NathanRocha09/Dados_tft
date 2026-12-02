"""Uso: uv run pipeline-tft [--tier challenger grandmaster] [--no-load]"""

import argparse
import logging
import sys

import requests

from pipeline_tft.extract import TIERS
from pipeline_tft.pipeline import run


def main() -> int:
    parser = argparse.ArgumentParser(prog="pipeline-tft", description="Pipeline de ligas de TFT")
    parser.add_argument("--tier", nargs="+", choices=TIERS, default=["challenger"])
    parser.add_argument("--no-load", action="store_true", help="não grava no banco")
    args = parser.parse_args()

    logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")

    try:
        for tier in args.tier:
            run(tier, load=not args.no_load)
    except (ValueError, requests.RequestException) as exc:
        logging.error("%s", exc)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
