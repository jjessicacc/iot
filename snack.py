#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import RPi.GPIO as GPIO
import ADC0834
import time
import random

# ===========================
# 1. 設定 (Configuration)
# ===========================
BtnPin = 22        # ボタン (Button)
RedPin = 23        # 赤色LED (Red LED)
BuzzerPin = 24     # ブザー (Buzzer)
GreenPin = 25      # 緑色LED (Green LED)

# ★ マップサイズを大きくしました (Map Size Increased)
MAP_W, MAP_H = 40, 20 

def setup():
    """ 初期化 (Setup) """
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(BtnPin, GPIO.IN, pull_up_down=GPIO.PUD_UP)
    
    # LEDとブザーの設定
    GPIO.setup(RedPin, GPIO.OUT)
    GPIO.setup(BuzzerPin, GPIO.OUT)
    GPIO.setup(GreenPin, GPIO.OUT)
    
    # 全てOFFにする
    GPIO.output(RedPin, GPIO.LOW)
    GPIO.output(BuzzerPin, GPIO.LOW) 
    GPIO.output(GreenPin, GPIO.LOW)
    
    ADC0834.setup()

def destroy():
    """ 終了処理 (Cleanup) """
    GPIO.output(RedPin, GPIO.LOW)
    GPIO.output(BuzzerPin, GPIO.LOW)
    GPIO.output(GreenPin, GPIO.LOW)
    ADC0834.destroy()
    GPIO.cleanup()

def clear_screen():
    print("\033c", end="")

def game_over_effect():
    """ ゲームオーバー演出 (Game Over Effect) """
    print("\n!!! GAME OVER !!!")
    for _ in range(5):
        GPIO.output(RedPin, GPIO.HIGH)
        GPIO.output(BuzzerPin, GPIO.HIGH) 
        time.sleep(0.1)
        GPIO.output(RedPin, GPIO.LOW)
        GPIO.output(BuzzerPin, GPIO.LOW)
        time.sleep(0.1)
    
    GPIO.output(BuzzerPin, GPIO.HIGH)
    time.sleep(0.5)
    GPIO.output(BuzzerPin, GPIO.LOW)

def eat_effect():
    """ 食事演出 (Eating Effect) """
    # 緑色LEDを一瞬点灯
    GPIO.output(GreenPin, GPIO.HIGH)
    time.sleep(0.05) 
    GPIO.output(GreenPin, GPIO.LOW)

def main():
    setup()
    
    while True:
        # === ゲーム初期化 ===
        # 蛇の初期位置も少し調整
        snake = [(20, 10), (19, 10), (18, 10)]
        direction = 'RIGHT'
        score = 0
        food = (30, 10)
        game_running = True
        
        clear_screen()
        print("=== READY? (Press Button) ===")
        while GPIO.input(BtnPin) == 1:
            time.sleep(0.1)
        
        print("GO!")
        time.sleep(0.5)
        
        # === ゲームループ ===
        while game_running:
            # 1. 入力
            x_val = ADC0834.getResult(0)
            y_val = ADC0834.getResult(1)
            btn_val = GPIO.input(BtnPin)
            
            # 2. 方向制御
            new_dir = direction
            if x_val < 80: new_dir = 'LEFT'
            elif x_val > 170: new_dir = 'RIGHT'
            if y_val < 80: new_dir = 'UP'
            elif y_val > 170: new_dir = 'DOWN'
            
            if (direction == 'UP' and new_dir != 'DOWN') or \
               (direction == 'DOWN' and new_dir != 'UP') or \
               (direction == 'LEFT' and new_dir != 'RIGHT') or \
               (direction == 'RIGHT' and new_dir != 'LEFT'):
                 direction = new_dir

            # 3. 移動
            hx, hy = snake[0]
            if direction == 'UP':    hy -= 1
            elif direction == 'DOWN':  hy += 1
            elif direction == 'LEFT':  hx -= 1
            elif direction == 'RIGHT': hx += 1
            
            # 4. 判定
            die_msg = ""
            if hx < 0 or hx >= MAP_W or hy < 0 or hy >= MAP_H:
                game_running = False; die_msg = "Hit Wall"
            elif (hx, hy) in snake[:-1]:
                game_running = False; die_msg = "Hit Self"
            elif btn_val == 0:
                game_running = False; die_msg = "Exit"
                
            if not game_running:
                print(f"\n=== DIED: {die_msg} | Score: {score} ===")
                game_over_effect() 
                break

            # 5. 更新
            snake.insert(0, (hx, hy))
            if (hx, hy) == food:
                score += 1
                eat_effect() # 緑色LED
                food = (random.randint(0, MAP_W-1), random.randint(0, MAP_H-1))
            else:
                snake.pop()

            # 6. 描画
            clear_screen()
            buffer = "#" * (MAP_W + 2) + "\n"
            for y in range(MAP_H):
                line = "#"
                for x in range(MAP_W):
                    if (x, y) == snake[0]: line += "O"
                    elif (x, y) in snake[1:]: line += "o"
                    elif (x, y) == food: line += "*"
                    else: line += " "
                line += "#\n"
                buffer += line
            buffer += "#" * (MAP_W + 2) + "\n"
            buffer += f"Score: {score} | X:{x_val} Y:{y_val}"
            print(buffer)
            
            # 速度 (地圖大左，可以稍微快少少)
            time.sleep(0.15)

        # リプレイ
        print("Play Again? Press Button")
        time.sleep(1)
        while GPIO.input(BtnPin) == 1:
            time.sleep(0.1)

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        destroy()
    finally:
        destroy()

