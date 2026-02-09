#必要なモジュールをインポート
import RPi.GPIO as GPIO             #GPIO用のモジュールをインポート
import time                         #時間制御用のモジュールをインポート

#ポート番号の定義
Led_pin = 26                        #変数"Led_pin"に26を格納

#GPIOの設定
GPIO.setmode(GPIO.BCM)              #GPIOのモードを"GPIO.BCM"に設定
GPIO.setup(Led_pin, GPIO.OUT)       #GPIO26を出力モードに設定

#GPIOの電圧を制御
GPIO.output(Led_pin, GPIO.HIGH)     #GPIO26の出力を3.3Vにする
time.sleep(5)                       #5秒間待つ
GPIO.output(Led_pin, GPIO.LOW)      #GPIO26の出力を0Vにする

#GPIOをクリーンアップ
GPIO.cleanup()