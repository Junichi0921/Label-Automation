from __future__ import annotations

import pandas as pd

from label_automation.exceptions import DecisionError


class DecisionEngine:
    """
    Decision Table / 安規 / QX部番対応表を使って
    ラベルフォーマット番号や部番を決定する。

    変更が入りやすい業務ルールをここに集約する。
    """

    def __init__(self, logger, not_found_token: str = 'NOT FOUND'):
        self.logger = logger
        self.not_found_token = not_found_token

    def decide(
        self,
        pcd_df: pd.DataFrame,
        safety_df: pd.DataFrame,
        qx_df: pd.DataFrame,
        decision_df: pd.DataFrame,
    ) -> pd.DataFrame:
        if pcd_df.empty:
            raise DecisionError('PCD情報が空です。Step1 の結果を確認してください。')

        self.logger.info('[STEP2] 判定開始')
        result = pcd_df.copy()

        # 1) QX部番対応表をマージ（列名は実ファイルに合わせて調整）
        if 'MERCURY' in qx_df.columns:
            result = result.merge(
                qx_df,
                how='left',
                left_on='mercury',
                right_on='MERCURY',
                suffixes=('', '_qx'),
            )

        # 2) 安規情報を MERCURY キーでマージ（必要に応じて列名を変更）
        if 'MERCURY' in safety_df.columns:
            result = result.merge(
                safety_df,
                how='left',
                left_on='mercury',
                right_on='MERCURY',
                suffixes=('', '_safety'),
            )

        # 3) Decision Table 判定（サンプル実装）
        #    実際には decision_df の条件列と result の属性を突き合わせて format_no を決定する。
        if 'format_no' not in result.columns:
            result['format_no'] = self.not_found_token

        # 例: printer_category / feature / destination が一致する先頭行を採用
        required_cols = {'printer_category', 'feature', 'destination'}
        decision_has_cols = required_cols.issubset(set(decision_df.columns)) and 'format_no' in decision_df.columns
        if decision_has_cols:
            format_nos = []
            for _, row in result.iterrows():
                matched = decision_df[
                    (decision_df['printer_category'].fillna('') == str(row.get('printer_category', '') or ''))
                    & (decision_df['feature'].fillna('') == str(row.get('feature', '') or ''))
                    & (decision_df['destination'].fillna('') == str(row.get('destination', '') or ''))
                ]
                if matched.empty:
                    format_nos.append(self.not_found_token)
                else:
                    format_nos.append(str(matched.iloc[0]['format_no']))
            result['format_no'] = format_nos

        return result
