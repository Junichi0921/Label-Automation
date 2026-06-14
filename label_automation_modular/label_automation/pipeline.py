from __future__ import annotations

from pathlib import Path
import pandas as pd

from label_automation.config import Settings
from label_automation.logging_utils import setup_logger
from label_automation.models import PcdInfo
from label_automation.parsers.pcd_parser import PcdParser
from label_automation.repositories.excel_repository import ExcelRepository
from label_automation.services.decision_engine import DecisionEngine
from label_automation.services.mercury_client import MercuryGuiClient
from label_automation.services.output_builder import OutputBuilder


class LabelAutomationPipeline:
    def __init__(self, settings: Settings):
        self.settings = settings
        self.logger = setup_logger(
            'label_automation',
            level=settings.log_level,
            log_file=settings.log_file,
        )
        self.repo = ExcelRepository(self.logger)
        self.parser = PcdParser(self.logger)
        self.client = MercuryGuiClient(self.logger, settings.mercury_url)
        self.engine = DecisionEngine(self.logger, not_found_token=settings.not_found_token)
        self.output_builder = OutputBuilder(self.logger)

    def step1_collect_pcd(self) -> pd.DataFrame:
        tasks = self.repo.load_mercury_tasks(
            self.settings.input_mercury_file,
            self.settings.mercury_col,
        )

        records: list[PcdInfo] = []
        for task in tasks:
            try:
                raw_text = self.client.fetch_pcd_text(task.mercury)
                info = self.parser.parse(task.mercury, raw_text)
                records.append(info)
            except Exception:
                self.logger.exception('PCD取得失敗: %s', task.mercury)
                records.append(PcdInfo(mercury=task.mercury))

        df = self.parser.to_dataframe(records)
        self.repo.backup_file(self.settings.mercury_info_result_file, self.settings.backup_dir)
        self.repo.write_excel(df, self.settings.mercury_info_result_file, self.settings.pcd_sheet_name)
        return df

    def step2_decide_label(self) -> pd.DataFrame:
        pcd_df = self.repo.read_excel(self.settings.mercury_info_result_file)
        safety_df = self.repo.read_excel(self.settings.safety_excel_file)
        qx_df = self.repo.read_excel(self.settings.qx_map_file)
        decision_df = self.repo.read_excel(self.settings.decision_table_file)

        result_df = self.engine.decide(pcd_df, safety_df, qx_df, decision_df)
        output_path = self.settings.base_dir / 'label_decision_result.xlsx'
        self.repo.backup_file(output_path, self.settings.backup_dir)
        self.repo.write_excel(result_df, output_path, self.settings.decision_sheet_name)
        return result_df

    def step3_build_outputs(self) -> None:
        decision_path = self.settings.base_dir / 'label_decision_result.xlsx'
        decision_df = self.repo.read_excel(decision_path)

        approval_df = self.output_builder.build_approval_df(decision_df)
        bartender_df = self.output_builder.build_bartender_input_df(decision_df)

        self.repo.backup_file(self.settings.approval_excel_file, self.settings.backup_dir)
        self.repo.write_excel(approval_df, self.settings.approval_excel_file, self.settings.approval_sheet_name)
        self.repo.write_excel(bartender_df, self.settings.bartender_input_file, self.settings.bartender_sheet_name)

    def run(self, run_step1: bool = False, run_step2: bool = False, run_step3: bool = False) -> None:
        self.logger.info('ラベル自動化 開始')
        if run_step1:
            self.step1_collect_pcd()
        if run_step2:
            self.step2_decide_label()
        if run_step3:
            self.step3_build_outputs()
        self.logger.info('ラベル自動化 完了')
