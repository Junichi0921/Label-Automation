from __future__ import annotations

import argparse

from label_automation.config import Settings
from label_automation.pipeline import LabelAutomationPipeline


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description='ラベル自動化パイプライン')
    parser.add_argument('--step1', action='store_true', help='PCD-info取得を実行')
    parser.add_argument('--step2', action='store_true', help='Decision Table判定を実行')
    parser.add_argument('--step3', action='store_true', help='承認/Bartender用出力を実行')
    parser.add_argument('--all', action='store_true', help='Step1〜Step3をすべて実行')
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    settings = Settings()
    pipeline = LabelAutomationPipeline(settings)

    if args.all or not (args.step1 or args.step2 or args.step3):
        pipeline.run(run_step1=True, run_step2=True, run_step3=True)
        return

    pipeline.run(
        run_step1=args.step1,
        run_step2=args.step2,
        run_step3=args.step3,
    )


if __name__ == '__main__':
    main()
