import RPi.GPIO as GPIO
import time

# --- ピン設定 ---
SEGMENTS = [5, 6, 16, 20, 21, 19, 26,12]  # A, B, C, D, E, F, G, .
BUTTON = 17  # ボタンピン（※あなたの配線通りならそのまま）

# --- 数字パターン（共通カソード用）---
DIGITS = [
    [1,1,1,1,1,1,0,0],  # 0
    [0,1,1,0,0,0,0,0],  # 1
    [1,1,0,1,1,0,1,0],  # 2
    [1,1,1,1,0,0,1,0],  # 3
    [0,1,1,0,0,1,1,0],  # 4
    [1,0,1,1,0,1,1,0],  # 5
    [1,0,1,1,1,1,1,0],  # 6
    [1,1,1,0,0,0,0,0],  # 7
    [1,1,1,1,1,1,1,0],  # 8
    [1,1,1,1,0,1,1,0],  # 9
    [0,0,0,0,0,0,0,1]   #.
]

# --- GPIO設定 ---
GPIO.setmode(GPIO.BCM)
for pin in SEGMENTS:
    GPIO.setup(pin, GPIO.OUT)
    GPIO.output(pin, 0)

GPIO.setup(BUTTON, GPIO.IN, pull_up_down=GPIO.PUD_UP)

def display(num):
    """指定された数字を7セグメントに表示"""
    pattern = DIGITS[num]
    for i in range(8):
        GPIO.output(SEGMENTS[i], pattern[i])

count = 0
display(count)
button_pressed = False

print("Ctrl+Cで終了")

# ===== ここから変更入り =====
LONG_PRESS_TIME = 0.6   # 長押判定(秒)
AUTO_SPEED = 0.12       # 自動カウントの速度(秒)

try:
    while True:
        if GPIO.input(BUTTON) == GPIO.LOW:  # ボタンが押された
            start_time = time.time()

            if not button_pressed:
                # まず1回 +1
                count = (count + 1) % 11
                display(count)
                button_pressed = True

            time.sleep(0.05)  # チャタリング防止

            # ★ 長押し判定
            while GPIO.input(BUTTON) == GPIO.LOW:
                if time.time() - start_time >= LONG_PRESS_TIME:
                    # 長押しモード → 自動カウント
                    count = (count + 1) % 11
                    display(count)
                    time.sleep(AUTO_SPEED)
                else:
                    time.sleep(0.01)

        else:
            button_pressed = False

        time.sleep(0.01)



except KeyboardInterrupt:
    print("\n終了します")

finally:
    GPIO.cleanup()

