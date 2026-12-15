# オートクリックツール

クリック間隔を設定し、指定したキーで開始・停止する小さなTkinterアプリです。

## 制作状況

2024年の試作。GUIとクリック処理が残っています。

## 動作環境

Python 3.11 と Tkinter。Linuxで必要な場合はディストリビューションの Tkinter パッケージも導入してください。 pyautogui と pynput。グローバル入力を受け取れるデスクトップ環境で使います。

## 実行方法

リポジトリ直下で実行します。Windowsではコマンド内の `.venv/bin/python` を `.venv\Scripts\python.exe` に読み替えてください。

```sh
python -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python main.py
```

## 制約と残作業

OSごとの入力許可と、グローバルホットキーの実機検証が残っています。操作を自動化してよい自分の環境で実行してください。
