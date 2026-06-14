from __future__ import annotations

import re
from typing import Iterable

import pandas as pd

from label_automation.exceptions import ParseError
from label_automation.models import PcdInfo


class PcdParser:
    """商品構成書テキストを構造化データに変換する。"""

    _patterns = {
        'product_name': re.compile(r'^PRODUCT_NAME=(.*)$', re.IGNORECASE),
        'printer_category': re.compile(r'^PRINTER_CATEGORY=(.*)$', re.IGNORECASE),
        'country_variant': re.compile(r'^COUNTRY_VARIANT=(.*)$', re.IGNORECASE),
        'jan': re.compile(r'^JAN=(.*)$', re.IGNORECASE),
        'upc': re.compile(r'^UPC=(.*)$', re.IGNORECASE),
        'destination': re.compile(r'^DESTINATION=(.*)$', re.IGNORECASE),
        'feature': re.compile(r'^FEATURE=(.*)$', re.IGNORECASE),
        'wifi': re.compile(r'^WIFI=(.*)$', re.IGNORECASE),
        'battery': re.compile(r'^BATTERY=(.*)$', re.IGNORECASE),
    }

    def __init__(self, logger):
        self.logger = logger

    def parse(self, mercury_code: str, raw_text: str) -> PcdInfo:
        if not raw_text or not raw_text.strip():
            raise ParseError(f'PCDテキストが空です: {mercury_code}')

        info = PcdInfo(mercury=mercury_code)
        lines = [line.strip() for line in raw_text.splitlines() if line.strip()]

        for line in lines:
            for field_name, pattern in self._patterns.items():
                match = pattern.match(line)
                if not match:
                    continue
                value = match.group(1).strip()
                if field_name in {'wifi', 'battery'}:
                    setattr(info, field_name, value.lower() in {'true', '1', 'yes', 'y'})
                else:
                    setattr(info, field_name, value)

        return info

    def to_dataframe(self, records: Iterable[PcdInfo]) -> pd.DataFrame:
        return pd.DataFrame([r.to_dict() for r in records])
