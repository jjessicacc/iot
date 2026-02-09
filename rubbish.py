#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import RPi.GPIO as GPIO
from rpi_lcd import LCD
import time

# ===========================
# 1. ピン配置設定 (Pin Config)
# ===========================
SERVO_PIN = 12  # サーボモータ
TRIG_PIN  = 23  # 超音波センサー (Trig)
ECHO_PIN  = 24  # 超音波センサー (Echo)

# ===========================
# 2. 初期化 (Setup)
# ===========================
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

# LCD設定
try:
    lcd = LCD()
except:
    print("LCD Error: I2Cの設定を確認してください")

# サーボモータ設定
GPIO.setup(SERVO_PIN, GPIO.OUT)
servo = GPIO.PWM(SERVO_PIN, 50) 
servo.start(0)

# 超音波センサー設定
GPIO.setup(TRIG_PIN, GPIO.OUT)
GPIO.setup(ECHO_PIN, GPIO.IN)

# ===========================
# 3. 補助関数 (Helper Functions)
# ===========================

def get_distance():
    """ 距離を測定 (cm) """
    GPIO.output(TRIG_PIN, True)
    time.sleep(0.00001)
    GPIO.output(TRIG_PIN, False)

    start_time = time.time()
    stop_time = time.time()

    while GPIO.input(ECHO_PIN) == 0:
        start_time = time.time()

    while GPIO.input(ECHO_PIN) == 1:
        stop_time = time.time()

    time_elapsed = stop_time - start_time
    distance = (time_elapsed * 34300) / 2
    return distance

def set_servo(angle):
    """ サーボモータを動かす """
    duty = 2.5 + (12.0 - 2.5) * (angle + 90) / 180
    servo.ChangeDutyCycle(duty)
    time.sleep(0.5)
    servo.ChangeDutyCycle(0) # 信号停止（ジッター防止）

# ===========================
# 4. メインループ (Main Loop)
# ===========================
def main():
    try:
        print("System Ready...")
        set_servo(0) # 最初は閉じる
        
        # 現在の状態を記録する変数 (フラグ)
        # False = 閉まっている, True = 開いている
        is_open = False 
        
        while True:
            dist = get_distance()
            print(f"Distance: {dist:.1f} cm")
            lcd.text(f"Dist: {dist:.1f} cm", 2)
            
            # --- ロジック変更部分 (Logic Change) ---
            
            if dist < 10:
                # 手がある場合 (10cm未満)
                if not is_open:
                    # 「閉」→「開」に変わる瞬間だけ動く
                    print(">> Open Lid (Hold)")
                    lcd.text("Status: OPEN", 1)
                    set_servo(90) # 開ける
                    is_open = True # 「開いている」と記録
                else:
                    # すでに開いているなら、何もしない (開いたまま維持)
                    pass
                    
            else:
                # 手がない場合 (10cm以上)
                if is_open:
                    # 「開」→「閉」に変わる瞬間だけ動く
                    # 少し待ってから閉じる (1秒) - 誤動作防止
                    time.sleep(1) 
                    
                    print(">> Close Lid")
                    lcd.text("Status: CLOSE", 1)
                    set_servo(0) # 閉じる
                    is_open = False # 「閉まっている」と記録
                else:
                    lcd.text("Status: Ready", 1)
            
            time.sleep(0.2) # 反応速度を上げるため待機時間を短縮

    except KeyboardInterrupt:
        print("\nExit")
        lcd.clear()
        GPIO.cleanup()

if __name__ == '__main__':
    main()

