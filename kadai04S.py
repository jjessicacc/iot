import RPi.GPIO as GPIO
import time

# --- ピン設定 ---
SEGMENTS = [5, 6, 16, 20, 21, 19, 26, 12]  # A, B, C, D, E, F, G, .
BUTTON = 17   # + ボタン
btn_min = 24  # - ボタン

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
    [0,0,0,0,0,0,0,1]   # .
]

# GPIO setup
GPIO.setmode(GPIO.BCM)
for pin in SEGMENTS:
    GPIO.setup(pin, GPIO.OUT)
    GPIO.output(pin, 0)

GPIO.setup(BUTTON, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(btn_min, GPIO.IN, pull_up_down=GPIO.PUD_UP)

def display(num):
    pattern = DIGITS[num]
    for i in range(8):
        GPIO.output(SEGMENTS[i], pattern[i])

count = 0
display(count)
print("Ctrl+Cで終了")

LONG_PRESS_TIME = 0.6
AUTO_SPEED = 0.12

try:
    while True:

        # + ボタン処理
        if GPIO.input(BUTTON) == GPIO.LOW:
            start = time.time()
            count = (count + 1) % 11
            display(count)
            time.sleep(0.15)

            while GPIO.input(BUTTON) == GPIO.LOW:
                if time.time() - start >= LONG_PRESS_TIME:
                    count = (count + 1) % 11
                    display(count)
                    time.sleep(AUTO_SPEED)
                else:
                    time.sleep(0.01)

        # - ボタン処理
        if GPIO.input(btn_min) == GPIO.LOW:
            start = time.time()
            count = (count - 1) % 11
            display(count)
            time.sleep(0.15)

            while GPIO.input(btn_min) == GPIO.LOW:
                if time.time() - start >= LONG_PRESS_TIME:
                    count = (count - 1) % 11
                    display(count)
                    time.sleep(AUTO_SPEED)
                else:
                    time.sleep(0.01)

        time.sleep(0.01)

except KeyboardInterrupt:
    print("\n終了します")

finally:
    GPIO.cleanup()

