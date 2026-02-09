#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import RPi.GPIO as GPIO
import ADC0834
import time
import random

# ===========================
# 1. 設定 (Configuration)
# ===========================
BtnPin = 22
RedPin = 23
BuzzerPin = 24
GreenPin = 25

# 地圖大小 (太高會閃，15行剛好)
MAP_W, MAP_H = 20, 15 

def setup():
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(BtnPin, GPIO.IN, pull_up_down=GPIO.PUD_UP)
    GPIO.setup(RedPin, GPIO.OUT)
    GPIO.setup(BuzzerPin, GPIO.OUT)
    GPIO.setup(GreenPin, GPIO.OUT)
    
    # 全部關閉
    GPIO.output(RedPin, GPIO.LOW)
    GPIO.output(BuzzerPin, GPIO.LOW) 
    GPIO.output(GreenPin, GPIO.LOW)
    
    ADC0834.setup()

def destroy():
    GPIO.output(RedPin, GPIO.LOW)
    GPIO.output(BuzzerPin, GPIO.LOW)
    GPIO.output(GreenPin, GPIO.LOW)
    ADC0834.destroy()
    GPIO.cleanup()

def clear_screen():
    # 強制清空 Terminal 畫面
    print("\033c", end="")

def game_over_effect():
    """ 撞車特效：紅燈閃 + 必必聲 """
    print("\n!!! CRASH !!!")
    for _ in range(3):
        GPIO.output(RedPin, GPIO.HIGH)
        GPIO.output(BuzzerPin, GPIO.HIGH) 
        time.sleep(0.1)
        GPIO.output(RedPin, GPIO.LOW)
        GPIO.output(BuzzerPin, GPIO.LOW)
        time.sleep(0.1)

def main():
    setup()
    
    while True:
        # === 遊戲初始化 ===
        car_x = MAP_W // 2    # 車的位置 (X)
        car_y = MAP_H - 1     # 車的位置 (Y) 固定在最底
        score = 0
        obstacles = []        # 障礙物列表
        game_running = True
        speed = 0.15          # 遊戲速度
        
        # === 倒數 ===
        clear_screen()
        print("=== RACING GAME ===")
        print("Press Button to Start...")
        while GPIO.input(BtnPin) == 1:
            time.sleep(0.1)
            
        print("3...")
        time.sleep(0.5)
        print("2...")
        time.sleep(0.5)
        print("1... GO!")
        time.sleep(0.5)

        # === 遊戲迴圈 ===
        while game_running:
            # 1. 讀取輸入
            x_val = ADC0834.getResult(0)
            btn_val = GPIO.input(BtnPin)
            
            # 2. 控制賽車 (左/右)
            # 左轉
            if x_val < 80 and car_x > 0:
                car_x -= 1
            # 右轉
            elif x_val > 170 and car_x < MAP_W - 1:
                car_x += 1
            
            # Turbo 加速 (按住掣)
            current_delay = speed
            if btn_val == 0:
                current_delay = 0.05 # 超快
                score += 1 # 加分

            # 3. 生成障礙物 (隨機)
            if random.randint(0, 100) < 20: # 20% 機率
                obs_x = random.randint(0, MAP_W - 1)
                obstacles.append([obs_x, 0]) # [x, y]
            
            # 4. 移動障礙物 & 碰撞檢查
            new_obstacles = []
            hit = False
            
            for obs in obstacles:
                obs[1] += 1 # 向下掉
                
                # 檢查有沒有撞車
                if obs[1] == car_y and obs[0] == car_x:
                    hit = True
                
                # 如果還沒出界，保留它
                if obs[1] < MAP_H:
                    new_obstacles.append(obs)
                else:
                    # 成功避開，加分
                    score += 1
                    if score % 10 == 0: # 每10分閃綠燈
                        GPIO.output(GreenPin, GPIO.HIGH)
                    else:
                        GPIO.output(GreenPin, GPIO.LOW)
            
            obstacles = new_obstacles
            
            if hit:
                clear_screen()
                print(f"\n=== GAME OVER! Score: {score} ===")
                game_over_effect()
                break

            # 5. 繪畫畫面 (最重要!)
            clear_screen()
            buffer = "|" + "-" * MAP_W + "|\n" # 頂部
            
            for y in range(MAP_H):
                line = "|"
                for x in range(MAP_W):
                    char = " "
                    
                    # 畫車
                    if x == car_x and y == car_y:
                        char = "A" # 車
                    
                    # 畫障礙物
                    for obs in obstacles:
                        if obs[0] == x and obs[1] == y:
                            char = "*" # 石頭
                    
                    line += char
                line += "|\n"
                buffer += line
            
            buffer += "|" + "-" * MAP_W + "|\n"
            buffer += f"Score: {score} | Stick X: {x_val}"
            print(buffer)
            
            GPIO.output(GreenPin, GPIO.LOW) # 熄綠燈
            time.sleep(current_delay)

        # 輸了，問重玩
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

