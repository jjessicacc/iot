#!/usr/bin/env python3

import RPi.GPIO as GPIO
import ADC0834
import time
import math

# --- ピン配置設定 ---
BuzzerPin = 26

def setup():
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(BuzzerPin, GPIO.OUT)
    
    # 【修正1】初期状態をLOWに設定（LOWで消音とする）
    GPIO.output(BuzzerPin, GPIO.LOW)
    
    ADC0834.setup()

def destroy():
    # 終了時にブザーを止める（消音）
    GPIO.output(BuzzerPin, GPIO.LOW)
    GPIO.cleanup()

def loop():
    print("課題07 (修正版) 開始：温度 >= 31C° で警報")
    while True:
        # 1. データの読み取りと計算
        analogVal = ADC0834.getResult()
        if analogVal == 0: continue

        Vr = 5 * float(analogVal) / 255
        Rt = 10000 * Vr / (5 - Vr)
        temp = 1/(((math.log(Rt / 10000)) / 3950) + (1 / (273.15+25)))
        temp = temp - 273.15
        
        print(f'現在の温度: {temp:.2f} C°')

        # ---------------------------------------------------------
        # ロジック修正：HIGH = 鳴る / LOW = 静音
        # ---------------------------------------------------------
        if temp >= 31:
            GPIO.output(BuzzerPin, GPIO.HIGH)  # 【修正】HIGHで鳴らす
            print("【警告】31C°を超えました！")
        else:
            GPIO.output(BuzzerPin, GPIO.LOW)   # 【修正】LOWで消音
        
        time.sleep(0.2)

if __name__ == '__main__':
    setup()
    try:
        loop()
    except KeyboardInterrupt: 
        destroy()

