class LabelAutomationError(Exception):
    """アプリケーション共通の基底例外。"""


class InputFileError(LabelAutomationError):
    """入力ファイル不備。"""


class MercuryAutomationError(LabelAutomationError):
    """Mercury / GUI 自動化に関する失敗。"""


class ParseError(LabelAutomationError):
    """PCDテキスト解析に関する失敗。"""


class DecisionError(LabelAutomationError):
    """Decision Table 判定に関する失敗。"""
