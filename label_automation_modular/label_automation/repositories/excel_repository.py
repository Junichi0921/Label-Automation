from __future__ import annotations

from pathlib import Path
import datetime as dt
import shutil
from typing import Iterable

import pandas as pd

from label_automation.exceptions import InputFileError
from label_automation.models import MercuryTask


class ExcelRepository:
    def __init__(self, logger):
        self.logger = logger

    def read_excel(self, path: Path, **kwargs) -> pd.DataFrame:
        if not path.exists():
            raise InputFileError(f'ファイルが見つかりません: {path}')
        self.logger.info('Excel読込: %s', path)
        return pd.read_excel(path, engine='openpyxl', **kwargs)

    def write_excel(self, df: pd.DataFrame, path: Path, sheet_name: str = 'Sheet1') -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        self.logger.info('Excel保存: %s', path)
        with pd.ExcelWriter(path, engine='openpyxl', mode='w') as writer:
            df.to_excel(writer, index=False, sheet_name=sheet_name)

    def backup_file(self, path: Path, backup_dir: Path) -> Path | None:
        if not path.exists():
            return None
        backup_dir.mkdir(parents=True, exist_ok=True)
        stamp = dt.datetime.now().strftime('%Y%m%d_%H%M%S')
        backup_path = backup_dir / f'{path.stem}_{stamp}{path.suffix}'
        shutil.copy2(path, backup_path)
        self.logger.info('バックアップ作成: %s', backup_path)
        return backup_path

    def load_mercury_tasks(self, input_file: Path, col_name: str = 'MERCURY') -> list[MercuryTask]:
        df = self.read_excel(input_file, dtype={col_name: str})
        if col_name not in df.columns:
            raise InputFileError(f"{input_file} に列 '{col_name}' がありません。列一覧: {list(df.columns)}")
        series = df[col_name].dropna().astype(str).str.strip()
        tasks = [MercuryTask(mercury=value) for value in series if value]
        self.logger.info('MERCURY件数: %s', len(tasks))
        return tasks
