# オートクリックツール

指定した間隔で、カーソルの位置を繰り返しクリックするアプリです。間隔を画面で設定し、F10で開始、F12で停止、Escで終了します。

## 起動

Python 3.11とTkinterが必要です。

```sh
python -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python main.py
```

Windowsでは `.venv/bin/python` の代わりに `.venv\Scripts\python.exe` を使います。

環境によっては、アプリにマウス操作やキーボード入力の監視を許可する必要があります。
