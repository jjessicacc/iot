#必要なモジュールをインポート
import RPi.GPIO as GPIO             #GPIO用のモジュールをインポート
import time                         #時間制御用のモジュールをインポート
import sys                          #sysモジュールをインポート

#ポート番号の定義
Servo_pin = 21                      #変数"Servo_pin"に21を格納

#GPIOの設定
GPIO.setmode(GPIO.BCM)              #GPIOのモードを"GPIO.BCM"に設定
GPIO.setup(Servo_pin, GPIO.OUT)     #GPIO21を出力モードに設定

#PWMの設定
#サーボモータSG90の周波数は50[Hz]
Servo = GPIO.PWM(Servo_pin, 50)     #GPIO.PWM(ポート番号, 周波数[Hz])

Servo.start(0)                      #Servo.start(デューティ比[0-100%])

#while文で無限ループ
#サーボモータの角度をデューティ比で制御
#Servo.ChangeDutyCycle(デューティ比[0-100%])
while True:
    try:
        Servo.ChangeDutyCycle(2.5)     #デューティ比[2.5%] = -90°
        time.sleep(0.5)                #0.5秒間待つ
        Servo.ChangeDutyCycle(7.25)    #デューティ比[7.25%] = 0°
        time.sleep(0.5)                #0.5秒間待つ
        Servo.ChangeDutyCycle(12)      #デューティ比[12%] = +90°
        time.sleep(0.5)                #0.5秒間待つ
    except KeyboardInterrupt:          #Ctrl+Cキーが押された
        Servo.stop()                   #サーボモータをストップ
        GPIO.cleanup()                 #GPIOをクリーンアップ
        sys.exit()                     #プログラムを終了