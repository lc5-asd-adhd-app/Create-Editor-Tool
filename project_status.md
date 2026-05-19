# プロジェクト進捗状況

## 完了した作業
- ✅ CLAUDE.md の作成
- ✅ プロジェクトフォルダの構造を作成
  - `src/` - メインソースコード（word_processor, excel_processor, index_generator, formatter, utils）
  - `tests/` - テストコード（各機能別）
  - `data/` - テスト用データ（sample_documents, sample_glossaries, expected_outputs）
  - `docs/` - ドキュメント
  - `config/` - 設定ファイル
  - `output/` - 出力結果（.gitignore対象）
- ✅ Python パッケージ構造を整備（各ディレクトリに __init__.py を配置）
- ✅ .gitignore を設定（Python, IDE, OS, 出力フォルダを除外）
- ✅ FOLDER_STRUCTURE.md を作成（構造説明と開発フロー）

## 次に実施すること（優先順位順）
1. **開発環境をセットアップする**
   - `requirements.txt` に依存ライブラリを記録（python-docx, openpyxl など）
   - `setup.py` でパッケージ構成を定義
   - 仮想環境を作成してインストール

2. **最初の機能実装計画を立てる**
   - Word文書の読み込み機能（word_processor）から開始
   - 最初のテストコードを作成

## プロジェクト概要
- **目的**: 日本語で書かれた文字原稿を整理し、印刷所へ入稿できる形式にする
- **対応言語**: 日本語メイン、英語・フランス語・ドイツ語などの専門用語・文献名が混在（比率は高くない）
- **入力形式**: Word文書（.docx）
- **処理対象**: 用語整理、索引作成、フォーマット調整など
- **出力形式**: 印刷所入稿形式のWord文書

## 使用技術
- Word文書処理（python-docxなど検討予定）
- Excel処理（用語整理、索引作成用）
- 日本語テキスト処理
