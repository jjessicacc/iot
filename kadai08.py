import RPi.GPIO as GPIO
import time

# --- ピン配置設定（配線に基づく） ---
PIR_PIN = 17    # 赤外線センサー
RED_PIN = 18    # 赤LED
GREEN_PIN = 27  # 青LED（緑色LED）

def setup():
    # GPIOの初期化
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(PIR_PIN, GPIO.IN)
    GPIO.setup(RED_PIN, GPIO.OUT)
    GPIO.setup(GREEN_PIN, GPIO.OUT)

def loop():
    # 初期状態：赤点灯、青消灯
    GPIO.output(RED_PIN, GPIO.HIGH)
    GPIO.output(GREEN_PIN, GPIO.LOW)
    print("システム起動：赤信号で待機中...")

    while True:
        # センサー状態の検出
        pir_val = GPIO.input(PIR_PIN)

        # -------------------------------------------------------
        # ロジック 1: 赤外線センサーが反応したら
        # -------------------------------------------------------
        if pir_val == GPIO.HIGH:
            print("【歩行者検知】")

            # ロジック 1 (続き): 赤から青に（赤消灯、青点灯）
            GPIO.output(RED_PIN, GPIO.LOW)
            GPIO.output(GREEN_PIN, GPIO.HIGH)
            
            # -------------------------------------------------------
            # ロジック 2: 15秒待機する
            # -------------------------------------------------------
            print("青信号：渡ってください (15秒)")
            time.sleep(15)

            # -------------------------------------------------------
            # ロジック 3: 青が5秒間点滅（0.5秒サイクル）する
            # (0.25秒消灯 + 0.25秒点灯 = 0.5秒サイクル)
            # 合計10回点滅 (5秒 / 0.5秒 = 10回)
            # -------------------------------------------------------
            print("青信号：まもなく変わります (点滅 5秒)")
            for i in range(10):
                GPIO.output(GREEN_PIN, GPIO.LOW)  # 消灯
                time.sleep(0.25)
                GPIO.output(GREEN_PIN, GPIO.HIGH) # 点灯
                time.sleep(0.25)
            
            # 点滅終了、青LEDを確実に消灯
            GPIO.output(GREEN_PIN, GPIO.LOW)

            # -------------------------------------------------------
            # ロジック 4: 5秒たったら赤にする
            # (点滅の5秒が終わったら、という意味)
            # -------------------------------------------------------
            GPIO.output(RED_PIN, GPIO.HIGH)
            print("赤信号：止まれ")

            # センサーの連続反応を防ぐため、少し待機
            time.sleep(1)

            # -------------------------------------------------------
            # ロジック 6: 1に戻る（繰り返し）
            # -------------------------------------------------------
            print("--- 検知モードに戻る ---")

        else:
            # 反応がない時、赤点灯を維持
            GPIO.output(RED_PIN, GPIO.HIGH)
            GPIO.output(GREEN_PIN, GPIO.LOW)
            time.sleep(0.1)

def destroy():
    # GPIO設定のクリーンアップ、全消灯
    GPIO.output(RED_PIN, GPIO.LOW)
    GPIO.output(GREEN_PIN, GPIO.LOW)
    GPIO.cleanup()

if __name__ == '__main__':
    setup()
    try:
        loop()
    except KeyboardInterrupt:
        destroy()


