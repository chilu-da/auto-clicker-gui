import tkinter as tk
import pyautogui
import time
import threading
from pynput import keyboard

# フラグを使用して連打の状態を管理
clicking = False
click_interval = 0.1  # 初期クリック間隔（秒）

def auto_click():
    global clicking, click_interval
    while True:
        if clicking:
            pyautogui.click()
            time.sleep(click_interval)

def start_clicking():
    global clicking
    clicking = True
    status_label.config(text="状態: 連打中")

def stop_clicking():
    global clicking
    clicking = False
    status_label.config(text="状態: 停止中")

def on_close():
    global clicking
    clicking = False
    root.destroy()

def update_interval():
    global click_interval
    try:
        interval = float(entry.get())
        if interval > 0:
            click_interval = interval
            status_label.config(text=f"状態: 連打停止中（間隔: {click_interval}秒）")
        else:
            status_label.config(text="エラー: 間隔は正の数でなければなりません")
    except ValueError:
        status_label.config(text="エラー: 有効な数値を入力してください")

# メインウィンドウの設定
root = tk.Tk()
root.title("オートクリックツール")
root.geometry("400x300")

# ステータスラベル
status_label = tk.Label(root, text="状態: 停止中", font=("Helvetica", 14))
status_label.pack(pady=10)

# 説明ラベル
info_label = tk.Label(root, text="F10キーを押して連打開始\nF12キーを押して連打停止\nESCキーを押して終了", font=("Helvetica", 12))
info_label.pack(pady=10)

# 間隔入力ラベル
interval_label = tk.Label(root, text="クリック間隔（秒）を入力してください:", font=("Helvetica", 12))
interval_label.pack(pady=10)

# 間隔入力エントリ
entry = tk.Entry(root, font=("Helvetica", 12))
entry.pack(pady=10)
entry.insert(0, "0.1")  # デフォルト値を設定

# 更新ボタン
update_button = tk.Button(root, text="更新", font=("Helvetica", 12), command=update_interval)
update_button.pack(pady=10)

# 連打スレッドの開始
click_thread = threading.Thread(target=auto_click)
click_thread.daemon = True
click_thread.start()

# キーのバインド
def on_press(key):
    if key == keyboard.Key.f10:
        start_clicking()
    elif key == keyboard.Key.f12:
        stop_clicking()

def on_release(key):
    if key == keyboard.Key.esc:
        on_close()

listener = keyboard.Listener(on_press=on_press, on_release=on_release)
listener.start()

# 閉じるボタンの処理
root.protocol("WM_DELETE_WINDOW", on_close)

# メインループの開始
root.mainloop()
