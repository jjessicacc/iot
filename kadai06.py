import RPi.GPIO as GPIO
import time
import sys

# ピン番号（BCM）
BeepPin = 26      # ブザー
SwitchPin = 19    # スイッチ入力

def setup():
    GPIO.setmode(GPIO.BCM)

    # ブザー出力（初期はOFF）
    GPIO.setup(BeepPin, GPIO.OUT, initial=GPIO.HIGH)

    # スイッチ入力（内部プルアップ）
    GPIO.setup(SwitchPin, GPIO.IN, pull_up_down=GPIO.PUD_UP)

setup()



last_state = "OFF"   # 最初は OFF 狀態

try:
    while True:
        sw = GPIO.input(SwitchPin)

        if sw == GPIO.HIGH:         # スイッチが押された（GNDに落ちた）
            state = "OFF"
            GPIO.output(BeepPin, GPIO.LOW)   # ブザー ON
        else:
            state = "ON"
            GPIO.output(BeepPin, GPIO.HIGH)  # ブザー OFF

        # 狀態有改變先 print（避免每 0.05 秒狂印）
        if state != last_state:
            print("Buzzer", state)
            last_state = state

        time.sleep(0.05)

except KeyboardInterrupt:
    GPIO.output(BeepPin, GPIO.LOW)
    GPIO.cleanup()
    sys.exit()
