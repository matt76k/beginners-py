# Python練習帳

プログラミング初心者向けのPython入門書です。

## 概要

本書は、プログラミングをはじめて学ぶ人向けに書かれた入門書です。Pythonを使って、プログラミングの基礎（逐次・分岐・反復）から関数と再帰まで学びます。

## 内容

- **第1章: プログラミングの基本**
  - データ型（文字列、数値、リスト）
  - 変数
  - 制御構造（逐次・分岐・反復）
  - エラーの読み方

- **第2章: 演習問題**
  - 100の鍛：プログラムを書く能力を鍛える問題
  - 42の錬：プログラムを読む能力を鍛える問題
  - 理解度チェック50：理解度を確認する3択問題

- **第3章: 関数**
  - 関数の作り方と使い方
  - 再帰関数

- **総復習**
  - 全章の要点と確認問題

## 開発環境

本プロジェクトは[uv](https://github.com/astral-sh/uv)で管理されています。

### 必要なもの

- Python 3.12以上
- uv
- Node.js（Jupyter Book 2 が使う）
- pandoc（EPUBを作る場合）

### セットアップ

```bash
uv sync
```

### ローカルでのビルド

HTML形式でビルド：

```bash
(cd book && uv run jupyter book build --html --strict)
```

ビルドされたHTMLは `book/_build/html/` に生成されます。

### EPUB形式のビルド

Jupyter Book 2（mystmd）はEPUBを直接出力できないため、ビルド済みのHTMLから本文を取り出して[pandoc](https://pandoc.org/)でepub3に変換します。
先にHTMLをビルドしてから実行してください。

```bash
uv run python src/build_epub.py   # 出力: book/exports/book.epub
```

### Kindle用カバー画像の生成

```bash
magick book/cover.png -resize 1600x2560 cover_kindle.jpg
```

## GitHub Pages

このプロジェクトは、`main`ブランチの`book/**`・`pyproject.toml`・ワークフローに変更があると、自動的にGitHub Pagesにデプロイされます（`BASE_URL=/beginners-py`）。

## ライセンス

Copyright 2025, 鳳凰院 龍聖