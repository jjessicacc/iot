#必要なモジュールをインポート
import RPi.GPIO as GPIO #GPIO用のモジュールをインポート
import time
import sys

#ポート番号の定義
Sw_pin = 26

#GPIOの設定
GPIO.setmode(GPIO.BCM)
#GPIO26を入力モードに設定してプルダウン抵抗を有効にする
GPIO.setup(Sw_pin, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

print()

#while文で無限ループ
#GPIO26の入力を読み取る

while True:
   try:
      print(GPIO.input(Sw_pin))
      time.sleep(0.5)
   except KeyboardInterrupt:
      GPIO.cleanup()
      sys.exit()