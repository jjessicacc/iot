#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import RPi.GPIO as GPIO
from mfrc522 import SimpleMFRC522
from rpi_lcd import LCD
import time

# ===========================
# 1. ユーザー設定 (User Config)
# ===========================
# ★ 登録済みのカードID (先ほど読み取ったIDを設定済み)
VALID_CARD_ID = 30629174430

# 正解のパスワード設定 (4桁)
CORRECT_PASSWORD = ['1', '2', '3', '4'] 

# ===========================
# 2. ピン配置定義 (Pin Definitions)
# ===========================
# ステータス表示用
GREEN_LED = 23
RED_LED   = 24
BUZZER    = 4     

# サーボモータ
SERVO_PIN = 12

# キーパッド (競合回避のためのピン設定)
KEY_ROWS = [5, 6, 13, 19]   # 行
KEY_COLS = [26, 16, 20, 21] # 列

# キーマップ定義
KEY_MAP = [
    ['1', '2', '3', 'A'],
    ['4', '5', '6', 'B'],
    ['7', '8', '9', 'C'],
    ['*', '0', '#', 'D']
]

# ===========================
# 3. 初期化 (Setup)
# ===========================
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

# --- ブザー設定 (PNPトランジスタ論理) ---
# PNP特性: LOW(0V)=鳴る, HIGH(3.3V)=止まる
# そのため、初期状態はHIGHにして音を止める
GPIO.setup(BUZZER, GPIO.OUT, initial=GPIO.HIGH)

# LED設定
GPIO.setup(GREEN_LED, GPIO.OUT)
GPIO.setup(RED_LED, GPIO.OUT)

# サーボモータ設定
GPIO.setup(SERVO_PIN, GPIO.OUT)
servo = GPIO.PWM(SERVO_PIN, 50) # 50Hz
servo.start(0)

# キーパッド設定
for row in KEY_ROWS:
    GPIO.setup(row, GPIO.OUT)
    GPIO.output(row, GPIO.LOW) 
for col in KEY_COLS:
    GPIO.setup(col, GPIO.IN, pull_up_down=GPIO.PUD_DOWN) 

# LCD設定
try:
    lcd = LCD() 
except:
    print("LCD Error: I2Cの設定を確認してください")

# RFIDリーダー設定
reader = SimpleMFRC522()

# ===========================
# 4. 補助関数 (Helper Functions)
# ===========================

def beep(times, duration=0.1):
    """ ブザー制御 (PNP版: LOWでON, HIGHでOFF) """
    for _ in range(times):
        GPIO.output(BUZZER, GPIO.LOW)   # LOW = 鳴る
        time.sleep(duration)
        GPIO.output(BUZZER, GPIO.HIGH)  # HIGH = 止まる
        time.sleep(duration)

def set_servo(angle):
    """ サーボモータ角度制御 """
    # 計算式: 0度=2.5, 180度=12.5
    duty = 2.5 + (12.0 - 2.5) * (angle + 90) / 180
    servo.ChangeDutyCycle(duty)
    time.sleep(0.5)
    servo.ChangeDutyCycle(0) # 信号停止（ジッター防止）

def read_keypad_input():
    """ キーパッド入力スキャン """
    for r_idx, row_pin in enumerate(KEY_ROWS):
        GPIO.output(row_pin, GPIO.HIGH) # 行を通電
        for c_idx, col_pin in enumerate(KEY_COLS):
            if GPIO.input(col_pin) == 1:
                # キー押下検知
                beep(1, 0.05) # 操作音
                
                # キーが離されるのを待つ (チャタリング防止)
                while GPIO.input(col_pin) == 1:
                    time.sleep(0.01)
                
                GPIO.output(row_pin, GPIO.LOW)
                return KEY_MAP[r_idx][c_idx]
        GPIO.output(row_pin, GPIO.LOW) # 行を遮断
    return None

def unlock_door():
    """ 解錠アクション """
    print(">> Access Granted!")
    lcd.clear()
    lcd.text("Access Granted!", 1)
    lcd.text("Door Opening...", 2)
    
    GPIO.output(GREEN_LED, GPIO.HIGH)
    beep(2, 0.1) # 成功音
    
    set_servo(90) # ドアを開ける (90度)
    
    time.sleep(3) # 3秒間開放
    
    # 施錠アクション
    lcd.text("Auto Locking...", 2)
    set_servo(0) # ドアを閉じる (0度)
    GPIO.output(GREEN_LED, GPIO.LOW)
    time.sleep(1)

def lock_warning():
    """ エラー警告 """
    print(">> Access Denied!")
    lcd.clear()
    lcd.text("Access Denied!", 1)
    lcd.text("Try Again...", 2)
    
    # 赤LED点滅 + 警報音
    for _ in range(3):
        GPIO.output(RED_LED, GPIO.HIGH)
        GPIO.output(BUZZER, GPIO.LOW)   # LOW = 鳴る
        time.sleep(0.1)
        GPIO.output(RED_LED, GPIO.LOW)
        GPIO.output(BUZZER, GPIO.HIGH)  # HIGH = 止まる
        time.sleep(0.1)

# ===========================
# 5. メインループ (Main Loop)
# ===========================
def main():
    try:
        print("System Ready...")
        set_servo(0) # 施錠状態を保証
        
        while True:
            # --- 状態1: 待機 (カード待ち) ---
            lcd.clear()
            lcd.text(" Smart Safe Box ", 1)
            lcd.text("Scan ID Card...", 2)
            
            # RFID読み取り
            id, text = reader.read()
            print(f"Card Detected: {id}")
            
            if id == VALID_CARD_ID:
                # --- 状態2: パスワード入力 ---
                beep(1, 0.2)
                lcd.clear()
                lcd.text("ID OK! Enter PW:", 1)
                
                input_code = []
                input_str = ""
                lcd.text("____", 2)
                
                start_time = time.time()
                while len(input_code) < 4:
                    # タイムアウト処理 (10秒)
                    if time.time() - start_time > 10:
                        lcd.clear()
                        lcd.text("Time Out!", 1)
                        beep(2, 0.5)
                        time.sleep(2)
                        break
                        
                    key = read_keypad_input()
                    if key:
                        print(f"Key: {key}")
                        input_code.append(key)
                        input_str += "*" # アスタリスク表示
                        lcd.text(input_str, 2)
                        start_time = time.time() # タイマーリセット
                
                # --- 状態3: 認証 ---
                if len(input_code) == 4:
                    if input_code == CORRECT_PASSWORD:
                        unlock_door()
                    else:
                        lock_warning()
            else:
                # カード不一致
                lcd.clear()
                lcd.text("Unknown Card!", 1)
                beep(3, 0.5)
                time.sleep(2)

    except KeyboardInterrupt:
        print("\nExit")
        lcd.clear()
        GPIO.cleanup()

if __name__ == '__main__':
    main()

