# Create-Editor-Tool 仕様書

## 1. プロジェクト概要

### 1.1 プロジェクト名
**Create-Editor-Tool** - 汎用出版原稿編集アプリケーション

### 1.2 目的
出版社の編集者が、Word原稿を受け取ってから印刷所に入稿するまでの各段階で必要な編集作業を自動化・効率化するツール。書籍ごとに異なる要件（用語、見出しパターン、フォーマット規則）に柔軟に対応できる汎用設計。

### 1.3 対象ユーザー
出版社の編集者（本人）

### 1.4 開発方針
- **モジュール化**: 各機能は独立したモジュールとして設計
- **設定駆動型**: 書籍ごとの要件を設定ファイル（Excel）で定義
- **ユーザー拡張可能**: 編集者が新しい統一ルールを追加・修正できる
- **安全性重視**: 自動修正より、修正候補を提示してユーザーが判断

---

## 2. MVP（Minimum Viable Product）スコープ

### 2.1 実装対象機能（優先順位順）

1. **書式統一機能（formatter）**
   - Word原稿のフォント、フォントサイズ、段落設定を統一
   - フォントファミリー、サイズ、字間を設定ファイルで定義可能

2. **原稿整理機能（manuscript_organizer）**
   - 用語統一：用語表をもとに単語を統一
   - 数字規則統一：1桁→全角、2桁以上→半角 など
   - カッコ規則統一：本文→全角（）、記号→半角() など
   - スペース、句読点、表記ゆれなどのテキスト正規化
   - すべてのルールはユーザー定義可能で、Excel設定ファイルで管理

3. **見出しパターン整理機能（heading_processor）**
   - Word原稿の見出しを指定されたパターンで統一
   - 見出しレベルごとに異なるスタイル（1, (1), (a), (ⅰ) など）に対応
   - 字下げ設定に対応
   - 明確な見出しを形成していない場合は修正しない（ユーザー判断）

### 2.2 実装対象外（今後の拡張）
- ✗ 校正紙（PDF）からの索引データ自動生成
- ✗ GUI/Webインターフェース（CLIベース）
- ✗ バージョン管理・マージ機能

---

## 3. アーキテクチャ概要

### 3.1 システム構成図

```
入力: Word原稿 (.docx)
   ↓
[word_processor]
  ├─ Word文書の読み込み
  └─ Word文書の書き込み（修正後）
   ↓
[formatter] - 書式統一
   ↓
[manuscript_organizer] - 原稿整理
   ├─ ルール定義読み込み（organization_rules.xlsx）
   ├─ terminology_unifier - 用語統一
   ├─ number_formatter - 数字規則統一
   ├─ bracket_formatter - カッコ規則統一
   ├─ text_normalizer - その他テキスト正規化
   └─ rule_engine - ルール実行エンジン（実行順序制御）
   ↓
[heading_processor] - 見出しパターン整理
   ├─ 見出しパターン定義読み込み（organization_rules.xlsx）
   ├─ heading_detector - 見出しの検出
   ├─ heading_formatter - 見出しの統一
   └─ safety_checker - 明確な見出しかどうか判定
   ↓
出力: 修正済みWord原稿 (.docx)
```

### 3.2 主要モジュール

#### word_processor/
- **責務**: Word文書（.docx）の読み込み・書き込み
- **主要クラス/関数**:
  - `load_document(filepath)` - .docxファイルを読み込み
  - `save_document(filepath)` - 修正後の文書を保存
  - `get_paragraphs()` - 段落のリストを取得
  - `get_text()` - 全文テキストを取得

#### manuscript_organizer/
- **責務**: テキスト統一ルールの定義・実行
- **特徴**:
  - ユーザー定義可能なルールエンジン
  - ルール実行順序を厳密に管理
  - 各ルール適用後のログ記録
- **主要サブモジュール**:
  - `rule_engine.py` - ルール読み込み・実行エンジン
  - `terminology_unifier.py` - 用語辞書ベースの置換
  - `number_formatter.py` - 数字規則適用
  - `bracket_formatter.py` - カッコ規則適用
  - `text_normalizer.py` - その他テキスト正規化

#### formatter/
- **責務**: Word原稿の書式（フォント、サイズ、段落）を統一
- **主要クラス/関数**:
  - `apply_font_settings(document, config)` - フォント設定を適用
  - `apply_paragraph_settings(document, config)` - 段落設定を適用

#### heading_processor/
- **責務**: 見出しレベルとフォーマットを統一
- **特徴**:
  - 複数レベルの見出しに対応
  - 字下げ自動設定
  - 明確な見出しでない場合は修正しない安全性機構
- **主要クラス/関数**:
  - `detect_headings(document)` - 見出しを検出
  - `format_headings(document, pattern_config)` - 見出しを統一
  - `is_valid_heading(text)` - 見出しとして妥当か判定

#### utils/
- **責務**: 共通ユーティリティ
- **含まれるもの**:
  - Excel読み込み（設定ファイル処理）
  - ロギング
  - テキスト処理ヘルパー関数

---

## 4. 設定ファイル仕様

### 4.1 統一ルール定義ファイル: `organization_rules.xlsx`

#### Sheet 1: 統一ルール一覧（rule_definitions）

| 列名 | 型 | 説明 | 例 |
|-----|---|-----|-----|
| **実行順** | 数値 | ルール実行順序（昇順で実行） | 1, 2, 3... |
| **ルールID** | 文字列 | ルールの一意識別子 | `term_001`, `num_001` |
| **ルール名** | 文字列 | ルール説明（ユーザー向け） | 用語統一、1桁数字を全角に |
| **ルールタイプ** | 文字列 | `dictionary` \| `regex_replace` \| `custom` | `dictionary` |
| **パターン/ソース** | 文字列 | 正規表現またはシート名 | `[0-9](?![0-9])` または `terminology` |
| **置換先** | 文字列 | 置換値またはトークン | `{fullwidth}` または `（$1）` |
| **有効** | チェック | ルールを適用するか | ✓ |
| **説明** | 文字列 | ルール詳細説明 | 補足情報 |

**実行順序の重要性**:
- ルール実行順序は **必ず昇順で実行**される
- 異なる順序で実行すると、置換結果が変わる可能性がある
- 例：用語統一してから数字規則を適用、という順序が重要

**ルールタイプ説明**:
- `dictionary`: 別シート（terminology など）から置換対象を参照
- `regex_replace`: 正規表現パターンで検索・置換
- `custom`: カスタムロジック（将来拡張用）

#### Sheet 2: 用語辞書（terminology）

| 列名 | 説明 |
|-----|------|
| **原文** | 統一前の単語 |
| **統一後** | 統一後の単語 |

例:
| 原文 | 統一後 |
|-----|-------|
| コンピューター | コンピュータ |
| インターネット | インターネット |
| データベース | データベース |

#### Sheet 3: 見出しパターン定義（heading_patterns）

| 列名 | 型 | 説明 | 例 |
|-----|---|-----|-----|
| **レベル** | 数値 | 見出しの階層レベル | 1, 2, 3... |
| **記号形式** | 文字列 | 見出しの記号パターン | `numeric` \| `parenthesis_numeric` \| `alpha` など |
| **フォーマット例** | 文字列 | 実際の見出し例 | `1, 2, 3...` または `(1), (2), (3)...` |
| **字下げ数** | 数値 | インデント（全角字数） | 0, 1, 2, 3... |
| **有効** | チェック | このレベルを適用するか | ✓ |

**見出しパターンの例**:

**パターンA**（例1での構成）:
| レベル | 記号形式 | フォーマット例 | 字下げ数 |
|-------|--------|------------|--------|
| 1 | numeric | 1, 2, 3... | 0 |
| 2 | parenthesis_numeric | (1), (2), (3)... | 1 |
| 3 | parenthesis_alpha | (a), (b), (c)... | 2 |
| 4 | parenthesis_roman | (ⅰ), (ⅱ), (ⅲ)... | 3 |
| 5 | parenthesis_fullwidth_katakana | (ア), (イ), (ウ)... | 4 |
| 6 | circled_numeric | ①, ②, ③... | 5 |
| 7 | uppercase_alpha | A, B, C... | 6 |
| 8 | parenthesis_uppercase_alpha | (A), (B), (C)... | 7 |

**パターンB**（例2での構成）:
| レベル | 記号形式 | フォーマット例 | 字下げ数 |
|-------|--------|------------|--------|
| 1 | uppercase_roman_dot | Ⅰ., Ⅱ., Ⅲ.... | 0 |
| 2 | parenthesis_numeric | (1), (2), (3)... | 1 |
| 3 | parenthesis_alpha | (a), (b), (c)... | 2 |

#### Sheet 4: 書式設定（formatting）

| 列名 | 説明 | 例 |
|-----|------|-----|
| **対象** | 対象（本文/見出しなど） | `body_text` |
| **設定項目** | 設定項目名 | `font_name`, `font_size`, `line_spacing` |
| **値** | 設定値 | `游ゴシック`, `10.5`, `1.5` |

---

## 5. ワークフロー

### 5.1 処理フロー

```
1. 入力Word原稿 (.docx) を選択
   ↓
2. 設定ファイル (organization_rules.xlsx) を選択
   ↓
3. [formatter] 書式統一を実行
   - フォント、サイズ、段落を統一
   ↓
4. [manuscript_organizer] 原稿整理を実行
   - organization_rules.xlsx から全ルールを読み込み
   - 実行順序に従って、各ルールを逐次実行
     - 実行順1: ルール1を適用
     - 実行順2: ルール2を適用
     - ...
   - 各ステップでログ記録
   ↓
5. [heading_processor] 見出しパターン整理を実行
   - 見出しパターン定義を読み込み
   - 各見出しレベルに対応する記号と字下げを適用
   - 明確な見出しでないテキストは修正しない
   ↓
6. 修正済みWord原稿を出力 (.docx)
   ↓
7. 実行ログを出力
```

### 5.2 ユーザーとシステムの相互作用

**ステップ1: 設定ファイルの準備**
- ユーザーが `organization_rules.xlsx` を準備
- 用語辞書、統一ルール、見出しパターンを定義
- 実行順序を設定

**ステップ2: ツールの実行**
- ツールが原稿とルール定義を読み込み
- 自動的に統一処理を実行

**ステップ3: 結果確認**
- 修正済み原稿と実行ログを確認
- 必要に応じてルール定義を修正して再実行

---

## 6. 安全性・エラーハンドリング

### 6.1 安全性原則

1. **見出し判定の厳密性**
   - 明確な見出しを形成していないテキストは修正しない
   - 修正提案を提示するが、ユーザーが最終判定

2. **ルール実行ログ**
   - 各ルール実行後、何がどう置換されたかを記録
   - ユーザーが修正内容を確認可能

3. **元ファイル保護**
   - 元ファイルは上書きしない
   - 修正版は新ファイルとして保存（例: `原稿_修正版.docx`）

### 6.2 エラーハンドリング

| エラー | 対応 |
|-------|------|
| 設定ファイルが見つからない | エラーメッセージを表示して終了 |
| 不正な正規表現パターン | ログに記録、該当ルールをスキップして続行 |
| Word文書の読み込み失敗 | エラーメッセージを表示して終了 |
| 見出しパターンの矛盾 | 警告ログを出力、処理続行 |

---

## 7. ファイル構成

```
Create-Editor-Tool/
├── src/
│   ├── word_processor/
│   │   ├── __init__.py
│   │   ├── document_loader.py
│   │   └── document_saver.py
│   ├── manuscript_organizer/
│   │   ├── __init__.py
│   │   ├── rule_engine.py
│   │   ├── terminology_unifier.py
│   │   ├── number_formatter.py
│   │   ├── bracket_formatter.py
│   │   └── text_normalizer.py
│   ├── formatter/
│   │   ├── __init__.py
│   │   └── style_applier.py
│   ├── heading_processor/
│   │   ├── __init__.py
│   │   ├── heading_detector.py
│   │   ├── heading_formatter.py
│   │   └── safety_checker.py
│   └── utils/
│       ├── __init__.py
│       ├── config_loader.py
│       ├── logger.py
│       └── text_utils.py
├── tests/
│   ├── test_word_processor/
│   ├── test_manuscript_organizer/
│   ├── test_formatter/
│   └── test_heading_processor/
├── data/
│   ├── sample_documents/
│   ├── sample_config/
│   └── expected_outputs/
├── docs/
│   ├── SPECIFICATIONS.md（このファイル）
│   ├── user_manual.md
│   └── development.md
└── config/
    └── default_config.xlsx
```

---

## 8. 技術スタック

- **言語**: Python 3.8+
- **Word処理**: `python-docx`
- **Excel処理**: `openpyxl`
- **テスト**: `pytest`
- **正規表現**: Pythonの標準 `re` モジュール

---

## 9. 今後の拡張（MVP後）

1. **GUI/Webインターフェース**
   - CLI からGUI/Web UI への移行

2. **索引自動生成**
   - PDF校正紙をもとに索引データを自動生成

3. **マージ・バージョン管理**
   - 複数の修正版をマージする機能
   - バージョン履歴管理

4. **カスタムプラグイン**
   - ユーザーが独自の処理ロジックを追加できる仕組み

5. **多言語対応**
   - 日本語以外の言語に対応

---

**仕様書バージョン**: 1.0  
**最終更新**: 2026-05-19
