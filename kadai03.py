# 必要なモジュールをインポート
import RPi.GPIO as GPIO
import time
import sys

# ポート番号の定義
btn = 26   # ボタン
led = 21   # LED

# GPIOの設定
GPIO.setmode(GPIO.BCM)
GPIO.setup(btn, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)
GPIO.setup(led, GPIO.OUT, initial=GPIO.LOW)

print("Ctrl+Cで終了")

try:
    while True:
        
        if GPIO.input(btn) == GPIO.HIGH:  # ボタン押された
            GPIO.output(led, GPIO.HIGH)   # LED点灯
        else:
            GPIO.output(led, GPIO.LOW)    # LED消灯
        time.sleep(0.05)

except KeyboardInterrupt:
    GPIO.cleanup()
    sys.exit()
