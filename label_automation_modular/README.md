# ラベル自動化（分割版サンプル）

## 目的
現行の `GetMERCURY2.py` を、以下の観点で保守しやすい構造に分割するための土台です。

- GUI 自動化と業務ロジックを分離する
- 変更が入りやすい設定値を `Settings` に集約する
- Step1 / Step2 / Step3 を個別実行できるようにする
- Decision Table 更新時の影響範囲を `DecisionEngine` に閉じ込める

## ディレクトリ構成

```text
label_automation_modular/
├─ main.py
├─ README.md
└─ label_automation/
   ├─ __init__.py
   ├─ config.py
   ├─ exceptions.py
   ├─ logging_utils.py
   ├─ models.py
   ├─ pipeline.py
   ├─ repositories/
   │  └─ excel_repository.py
   ├─ parsers/
   │  └─ pcd_parser.py
   └─ services/
      ├─ mercury_client.py
      ├─ decision_engine.py
      └─ output_builder.py
```

## 実行例

```bash
# すべて実行
python main.py --all

# PCD-info取得のみ
python main.py --step1

# 判定のみ
python main.py --step2

# 承認/Bartender入力作成のみ
python main.py --step3
```

## 実際に移植する順序
1. `services/mercury_client.py` の `fetch_pcd_text()` に、現行の GUI 自動化ロジックを移植する
2. `parsers/pcd_parser.py` に、商品構成書から本当に必要な項目の抽出ルールを実装する
3. `services/decision_engine.py` に、Decision Table の実運用条件を実装する
4. `services/output_builder.py` に、承認Excel/Bartender用の最終列構成を反映する
5. `config.py` のファイルパスやシート名を実環境に合わせて調整する

## 補足
- このサンプルは「構造改善」を優先したベース版です。
- `MercuryGuiClient` はあえて GUI 処理を隔離しているため、現時点ではダミー値を返す仮実装です。
- 実運用では pyautogui / pywin32 / クリップボード処理をこのクラスに閉じ込めてください。
