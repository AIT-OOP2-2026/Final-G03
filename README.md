# かくすとテスト

## 概要

大学生が授業資料やノートの写真を使って復習問題を作るためのGUIアプリです。用語を書き写す手間を減らし、図や前後の文章を見ながら答えを思い出せるようにします。

## 最初に実装する機能

1. トップ画面からPNG・JPEG・PDF画像を1枚開く。
2. 画像の赤字などを検出し、長方形のマスクで隠す。
3. マスクをクリックして、その箇所の答えを確認する。

## 開発環境

Python 3.13、PySide6（GUI）、OpenCV（色検出）を使用します。

macOSでは、プロジェクトのルートで以下を実行します。

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## ファイル構成

- `main.py` — アプリの起動と画面の接続
- `screens/home.py` — トップ画面と画像の選択
- `detection/color_detector.py` — 赤字などの検出
- `screens/note_view.py` — 画像とマスクの表示、答えの確認

マスクの範囲は、元画像の左上を原点とし、`x`、`y`、`width`、`height` をピクセル単位で受け渡します。
