#必要なモジュールをインポート
import RPi.GPIO as GPIO             #GPIO用のモジュールをインポート
import time                         #時間制御用のモジュールをインポート

#ポート番号の定義
#7セグで使用するポートをまとめて定義
seg_pin = [
   #A, B,  C,  D,  E,  F,  G, DP
    5, 6, 16, 20, 21, 19, 26, 12] #変数"seg_pin"にリストを格納

#GPIOの設定
GPIO.setmode(GPIO.BCM)              #GPIOのモードを"GPIO.BCM"に設定
GPIO.setup(seg_pin, GPIO.OUT)       #GPIO(8ヶ)を出力モードに設定

#7セグで"3"を表示するためのポート
seg_3 = [
   #A, B,  C,  D,  G
    5, 6, 16, 20, 26]               #変数"seg_3"にリストを格納

#GPIOの電圧を制御
GPIO.output(seg_3, GPIO.HIGH)       #GPIO(5ヶ)の出力をHigh(3.3V)にする
time.sleep(10)                      #10秒間待つ
GPIO.output(seg_3, GPIO.LOW)        #GPIO(5ヶ)の出力をLow(0V)にする

#GPIOをクリーンアップ
GPIO.cleanup()
