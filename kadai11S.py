#!/usr/bin/env python3
import RPi.GPIO as GPIO
from mfrc522 import SimpleMFRC522
import time

# --- 1. ピン配置の設定 ---
GREEN_LED = 27  # 認証成功（緑）
RED_LED = 18    # 認証失敗（赤）
SERVO_PIN = 12  # サーボモータ (GPIO 12)

# --- 2. カードIDの設定 ---
# ★重要★ 初回実行時に読み取ったIDをここに書き込んでください
# 例: VALID_ID = 849302841234
VALID_ID = 30629174430 

def setup():
    GPIO.setmode(GPIO.BCM)
    
    # LED設定
    GPIO.setup(GREEN_LED, GPIO.OUT)
    GPIO.setup(RED_LED, GPIO.OUT)
    GPIO.output(GREEN_LED, GPIO.LOW)
    GPIO.output(RED_LED, GPIO.LOW)

    # サーボモータ設定 (有効化済み)
    GPIO.setup(SERVO_PIN, GPIO.OUT)
    global p
    p = GPIO.PWM(SERVO_PIN, 50) # 50Hz
    p.start(0)

def SetAngle(angle):
    """ サーボモータの角度を変更する関数 """
    duty = angle / 18 + 2
    GPIO.output(SERVO_PIN, True)
    p.ChangeDutyCycle(duty)
    time.sleep(1)
    GPIO.output(SERVO_PIN, False)
    p.ChangeDutyCycle(0)

def unlock_door():
    """ 認証成功：緑LED点灯 ＆ サーボ90度 """
    print(">> 認証成功！ドアを開けます")
    
    # 緑LED点灯
    GPIO.output(GREEN_LED, GPIO.HIGH)
    
    # サーボを90度（解錠）
    SetAngle(90)
    
    # 5秒待機
    time.sleep(5)
    
    # 元に戻す
    print(">> ドアを閉めます")
    GPIO.output(GREEN_LED, GPIO.LOW)
    
    # サーボを0度（施錠）
    SetAngle(0)
    time.sleep(1)

def access_denied():
    """ 認証失敗：赤LED点灯 """
    print(">> 認証失敗！登録されていないカードです")
    
    # 赤LED点灯
    GPIO.output(RED_LED, GPIO.HIGH)
    time.sleep(2)
    GPIO.output(RED_LED, GPIO.LOW)

def loop():
    reader = SimpleMFRC522()
    print("カードをかざしてください (Ctrl+C で終了)")

    while True:
        try:
            # ID読み取り
            id, text = reader.read()
            print(f"\n読み取ったID: {id}")
            
            if id == VALID_ID:
                unlock_door()
            else:
                access_denied()
                
            time.sleep(1)
            
        except Exception as e:
            print(f"エラー発生: {e}")
            time.sleep(1)

def destroy():
    p.stop()
    GPIO.cleanup()

if __name__ == '__main__':
    setup()
    try:
        loop()
    except KeyboardInterrupt:
        destroy()

