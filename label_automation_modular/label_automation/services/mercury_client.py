from __future__ import annotations

from abc import ABC, abstractmethod
import webbrowser

from label_automation.exceptions import MercuryAutomationError


class MercuryClient(ABC):
    @abstractmethod
    def fetch_pcd_text(self, mercury_code: str) -> str:
        """MERCURYコードから商品構成書の生テキストを返す。"""


class MercuryGuiClient(MercuryClient):
    """
    現行の pyautogui / win32com / pygetwindow 等をこのクラスに閉じ込める。
    ここ以外から GUI 操作ライブラリを直接呼ばない。
    """

    def __init__(self, logger, mercury_url: str):
        self.logger = logger
        self.mercury_url = mercury_url

    def fetch_pcd_text(self, mercury_code: str) -> str:
        self.logger.info('[STEP1] PCD取得開始: %s', mercury_code)
        try:
            # NOTE:
            # 実運用では以下の TODO 部分へ現在の GUI 自動化ロジックを移植してください。
            # - webbrowser.open(self.mercury_url)
            # - 対象 MERCURY を検索
            # - 商品構成書の内容をクリップボード等から取得
            # - 必要なら Word 経由処理をここに閉じ込める
            webbrowser.open(self.mercury_url)

            # 仮実装: まずは構造だけ成立させるためのダミー値
            lines = [
                f'MERCURY={mercury_code}',
                'PRODUCT_NAME=sample',
                'PRINTER_CATEGORY=MFP',
                'COUNTRY_VARIANT=EUR',
                'JAN=1234567890123',
                'UPC=123456789012',
                'DESTINATION=EU',
                'FEATURE=FAX',
                'WIFI=True',
                'BATTERY=False',
            ]
            return '\n'.join(lines)
        except Exception as e:
            raise MercuryAutomationError(f'PCD取得失敗: {mercury_code} / {e}') from e
