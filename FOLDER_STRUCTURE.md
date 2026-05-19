# Create-Editor-Tool フォルダ構造説明

## ディレクトリ構成

```
Create-Editor-Tool/
├── src/                          # メインのソースコード
│   ├── word_processor/           # Word文書の読み込み・加工処理
│   ├── excel_processor/          # Excel処理（用語辞書、索引データ）
│   ├── index_generator/          # 索引の自動生成
│   ├── formatter/                # 印刷所入稿形式へのフォーマット調整
│   └── utils/                    # 共通ユーティリティ（日本語処理など）
│
├── tests/                        # テストコード
│   ├── test_word_processor/      # Word処理機能のテスト
│   ├── test_excel_processor/     # Excel処理機能のテスト
│   └── test_index_generator/     # 索引生成機能のテスト
│
├── data/                         # テスト用・サンプルデータ
│   ├── sample_documents/         # テスト用の原稿ファイル（.docx）
│   ├── sample_glossaries/        # テスト用の用語辞書（.xlsx）
│   └── expected_outputs/         # 期待される出力結果（確認用）
│
├── docs/                         # ドキュメント
│   ├── specifications.md         # 仕様書（印刷所要件など）
│   ├── user_manual.md            # ユーザーマニュアル
│   └── development.md            # 開発ガイド
│
├── config/                       # 設定ファイル
│   └── settings.json             # アプリケーション設定
│
├── output/                       # 処理結果の出力先（.gitignoreに追加予定）
│
├── CLAUDE.md                     # Claude Code ガイダンス
├── FOLDER_STRUCTURE.md           # このファイル
├── requirements.txt              # Python依存ライブラリ
├── setup.py                      # パッケージ設定
└── README.md                     # プロジェクト概要
```

## 各ディレクトリの役割

### `src/` - ソースコード
プロジェクトの中核機能を実装する場所。機能ごとにサブディレクトリに分割。

- **word_processor/**: Word文書(.docx)の読み込み、加工、保存
- **excel_processor/**: 用語辞書、索引データの読み書き
- **index_generator/**: 自動索引生成ロジック
- **formatter/**: 印刷所の要件に合わせたフォーマット調整
- **utils/**: 日本語テキスト処理など共通機能

### `tests/` - テストコード
各モジュールのテストをここに配置。テストファイルは `test_*.py` の命名規則を使用。

### `data/` - テストデータ
実際の開発やテストで使用するサンプルファイルを保管。GitHubで共有可能。

### `docs/` - ドキュメント
- 仕様書：印刷所の要件、入稿形式など
- ユーザーマニュアル：使用方法
- 開発ガイド：開発者向けの説明

### `config/` - 設定ファイル
アプリケーションの設定（フォーマット要件、言語設定など）

### `output/` - 出力結果
処理後のファイルが自動保存される場所。`.gitignore` に追加して Git追跡から除外。

## 開発フロー

1. **新しい機能を追加する**
   - `src/` に新しいモジュールを追加
   - `tests/` に対応するテストを追加
   - `docs/` に仕様を記録

2. **テストデータを管理する**
   - `data/sample_documents/` に原稿サンプル
   - `data/sample_glossaries/` に用語辞書サンプル
   - `data/expected_outputs/` に期待される結果

3. **テストを実行する**
   - `pytest tests/` で全テストを実行
   - 各モジュール単位でテスト可能

## 初期セットアップ時の推奨項目

- [ ] `.gitignore` を設定（outputフォルダを除外）
- [ ] `requirements.txt` に依存ライブラリを記記録
- [ ] `setup.py` でパッケージ構成を定義
- [ ] 最初のテストコード（`tests/test_word_processor/test_basic.py` など）を作成
