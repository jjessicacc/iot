#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import RPi.GPIO as GPIO
import time

# === 腳位設定 (跟返你張圖) ===
ADC_CS  = 22
ADC_CLK = 18
ADC_DIO = 17 
ADC_DO  = 27
JOY_BTN = 21

GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

# 初始化
GPIO.setup(ADC_CS, GPIO.OUT)
GPIO.setup(ADC_CLK, GPIO.OUT)
GPIO.setup(ADC_DIO, GPIO.OUT)
GPIO.setup(ADC_DO, GPIO.IN)
GPIO.setup(JOY_BTN, GPIO.IN)

def get_adc(channel):
    # ADC0834 讀取 Protocol
    GPIO.output(ADC_CS, GPIO.HIGH)
    GPIO.output(ADC_CS, GPIO.LOW)
    GPIO.output(ADC_CLK, GPIO.LOW)

    # Start Bit
    GPIO.output(ADC_DIO, 1); GPIO.output(ADC_CLK, 1); GPIO.output(ADC_CLK, 0)
    # SGL/DIF (Single Ended)
    GPIO.output(ADC_DIO, 1); GPIO.output(ADC_CLK, 1); GPIO.output(ADC_CLK, 0)
    # ODD/SIGN (Channel)
    GPIO.output(ADC_DIO, channel & 1); GPIO.output(ADC_CLK, 1); GPIO.output(ADC_CLK, 0)
    
    # MUX Settling
    GPIO.output(ADC_CLK, 1); GPIO.output(ADC_CLK, 0)

    # Read Data
    value = 0
    for i in range(8):
        GPIO.output(ADC_CLK, 1); GPIO.output(ADC_CLK, 0)
        value = (value << 1) | GPIO.input(ADC_DO)
    
    GPIO.output(ADC_CS, 1)
    return value

try:
    print("=== Joystick Tester ===")
    print("按 Ctrl+C 退出")
    while True:
        # 讀取 X, Y, 按鈕
        x = get_adc(0)
        y = get_adc(1)
        btn = GPIO.input(JOY_BTN)
        
        # 顯示數值
        # 正常情況：中間位大約 128 (或者 100-150 都正常)
        # 壞情況：長期 0 或 長期 255
        print(f"X: {x:3d} | Y: {y:3d} | Button: {btn}")
        time.sleep(0.2)

except KeyboardInterrupt:
    GPIO.cleanup()


