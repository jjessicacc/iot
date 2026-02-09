#!/usr/bin/env python3
import RPi.GPIO as GPIO
from mfrc522 import SimpleMFRC522
import time

# --- 1. ピン配置の設定 ---
# LEDのみ設定します
GREEN_LED = 27  # 認証成功（緑）
RED_LED = 18    # 認証失敗（赤）


VALID_ID = 30629174430

def setup():
    GPIO.setmode(GPIO.BCM)
    
    # LED設定
    GPIO.setup(GREEN_LED, GPIO.OUT)
    GPIO.setup(RED_LED, GPIO.OUT)
    
    # 初期状態：全消灯
    GPIO.output(GREEN_LED, GPIO.LOW)
    GPIO.output(RED_LED, GPIO.LOW)

def unlock_door():
    """ 認証成功時の動作（緑LEDのみ） """
    print(">> 認証成功！ (緑点灯 5秒)")
    
    # 緑LED点灯
    GPIO.output(GREEN_LED, GPIO.HIGH)
    
    # 5秒待機
    time.sleep(5)
    
    # 消灯
    GPIO.output(GREEN_LED, GPIO.LOW)

def access_denied():
    """ 認証失敗時の動作（赤LEDのみ） """
    print(">> 認証失敗！登録されていないカードです (赤点灯)")
    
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
            
            # IDチェック
            if id == VALID_ID:
                unlock_door()
            else:
                access_denied()
                
            time.sleep(1)
            
        except Exception as e:
            print(f"エラー発生: {e}")
            time.sleep(1)

def destroy():
    GPIO.cleanup()

if __name__ == '__main__':
    setup()
    try:
        loop()
    except KeyboardInterrupt:
        destroy()


