#必要なモジュールをインポート
import RPi.GPIO as GPIO #GPIO用のモジュールをインポート
import time #時間制御用のモジュールをインポート
import sys #sysモジュールをインポート

#ポート番号の定義
Led_pin = 26 #変数"Led_pin"に26を格納

#GPIOの設定
GPIO.setmode(GPIO.BCM) #GPIOのモードを"GPIO.BCM"に設定
GPIO.setup(Led_pin, GPIO.OUT) #GPIO26を出力モードに設定

try:
   #使用者輸入秒数
   t = int(input("時間(秒)-->"))

   #LED点灯
   GPIO.output(Led_pin, GPIO.HIGH) #GPIO26の出力をHigh(3.3V)にする
   time.sleep(t)

finally:
  GPIO.cleanup() #GPIOをクリーンアップ

  sys.exit()