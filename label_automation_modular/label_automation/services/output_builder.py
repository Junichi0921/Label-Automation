from __future__ import annotations

import pandas as pd


class OutputBuilder:
    def __init__(self, logger):
        self.logger = logger

    def build_approval_df(self, decision_df: pd.DataFrame) -> pd.DataFrame:
        self.logger.info('[STEP3] 承認Excel用データ作成')
        rename_map = {
            'mercury': 'MERCURY',
            'format_no': 'フォーマット番号',
            'QX部番': 'ラベルQX部番',
            'ラベルrev': 'ラベルrev',
            'qx_part_no': 'ラベルQX部番',
            'label_rev': 'ラベルrev',
        }
        available_cols = [c for c in rename_map.keys() if c in decision_df.columns]
        if not available_cols:
            return decision_df.copy()
        df = decision_df[available_cols].copy()
        return df.rename(columns={c: rename_map[c] for c in available_cols})

    def build_bartender_input_df(self, decision_df: pd.DataFrame) -> pd.DataFrame:
        self.logger.info('[STEP3] Bartender入力データ作成')
        return decision_df.copy()
