#必要なモジュールをインポート
import RPi.GPIO as GPIO #GPIO用のモジュールをインポート
import time #時間制御用のモジュールをインポート
import sys #sysモジュールをインポート

#ポート番号の定義
Led_red = 26 #変数"Led_pin"に26を格納
Led_yellow = 21 #変数"Led_pin"に21を格納

#GPIOの設定
GPIO.setmode(GPIO.BCM) #GPIOのモードを"GPIO.BCM"に設定
GPIO.setup(Led_red, GPIO.OUT) #GPIO26を出力モードに設定
GPIO.setup(Led_yellow, GPIO.OUT) #GPIO21を出力モードに設定

#while文で無限ループ
#GPIOの電圧を制御
while True:
 try:
  GPIO.output(Led_red, GPIO.HIGH) #GPIO26の出力をHigh(3.3V)にする
  GPIO.output(Led_yellow, GPIO.LOW) #GPIO26の出力をLow(0V)にする
  time.sleep(0.5) #0.5秒間待つ


  GPIO.output(Led_red,GPIO.LOW) #GPIO21の出力をHigh(3.3V)にする
  GPIO.output(Led_yellow,GPIO.HIGH) #GPIO21の出力をLow(0V)にする
  time.sleep(0.5) #0.5秒間待つ
 
  

 except KeyboardInterrupt: #Ctrl+Cキーが押された
  GPIO.cleanup() #GPIOをクリーンアップ
  sys.exit()