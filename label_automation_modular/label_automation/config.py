from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import logging


@dataclass(frozen=True)
class Settings:
    """業務で変更しやすい設定値をここに集約する。"""

    mercury_url: str = 'https://mercury.cgn.canon.co.jp/SubmitJsp?JSP=MercuryMenuF.jsp'

    base_dir: Path = Path('U:/')
    input_mercury_file: Path = Path('U:/input_MERCURY.xlsx')
    mercury_info_result_file: Path = Path('U:/MERCURY_info_result.xlsx')
    safety_excel_file: Path = Path('U:/anki.xlsx')
    qx_map_file: Path = Path('U:/Label_part_number.xlsx')
    decision_table_file: Path = Path('U:/LabelFormatDecisionTable.xlsx')
    approval_excel_file: Path = Path('U:/approval.xlsx')
    bartender_input_file: Path = Path('U:/bartender_input.xlsx')
    backup_dir: Path = Path('U:/backup')

    mercury_col: str = 'MERCURY'
    pcd_sheet_name: str = 'PCD_INFO'
    decision_sheet_name: str = 'DECISION'
    approval_sheet_name: str = 'APPROVAL'
    bartender_sheet_name: str = 'BARTENDER'

    not_found_token: str = 'NOT FOUND'
    log_level: int = logging.INFO
    log_file: Path = Path('label_automation.log')
