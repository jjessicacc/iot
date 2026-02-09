import RPi.GPIO as GPIO
import time

# --- 1. ピン配置設定 ---

# 超音波センサー（画像3に基づく）
TRIG_PIN = 23
ECHO_PIN = 24

# ブザー（GPIO 4 に接続）
BUZZER_PIN = 4

# LEDバーのGPIOリスト（画像2に基づく）
LED_PINS = [5, 6, 13, 19, 26, 25, 12, 16, 20, 21]

def setup():
    GPIO.setmode(GPIO.BCM)
    
    # 超音波センサーの設定
    GPIO.setup(TRIG_PIN, GPIO.OUT)
    GPIO.setup(ECHO_PIN, GPIO.IN)
    
    # ブザーの設定
    GPIO.setup(BUZZER_PIN, GPIO.OUT)
    GPIO.output(BUZZER_PIN, GPIO.HIGH) # デフォルトでOFF (PNPトランジスタの場合、HIGHで消音の可能性あり)
                                       # もし鳴りっぱなしなら、ここのHIGHをLOWに変えてください

    # LEDバーの設定
    for pin in LED_PINS:
        GPIO.setup(pin, GPIO.OUT)
        GPIO.output(pin, GPIO.HIGH) # 初期状態は全消灯

def get_distance():
    # 距離測定ロジック
    GPIO.output(TRIG_PIN, GPIO.HIGH)
    time.sleep(0.00001)
    GPIO.output(TRIG_PIN, GPIO.LOW)

    timeout = time.time()
    while GPIO.input(ECHO_PIN) == 0:
        pulse_start = time.time()
        if pulse_start - timeout > 0.1:
            return 0
            
    while GPIO.input(ECHO_PIN) == 1:
        pulse_end = time.time()
        if pulse_end - pulse_start > 0.1:
            return 0

    pulse_duration = pulse_end - pulse_start
    distance = pulse_duration * 17150
    return round(distance, 2)

def update_leds(dist):
    # LEDロジック：近いほど多く点灯 (100cm ~ 0cm)
    if dist >= 100:
        num_on = 0
    elif dist <= 0:
        num_on = 10
    else:
        num_on = 10 - int(dist // 10)
    
    if num_on > len(LED_PINS): num_on = len(LED_PINS)
    if num_on < 0: num_on = 0
    
    for i in range(len(LED_PINS)):
        if i < num_on:
            GPIO.output(LED_PINS[i], GPIO.LOW)  # 点灯
        else:
            GPIO.output(LED_PINS[i], GPIO.HIGH) # 消灯

def loop():
    print("課題9 (ブザー設定：10cm未満でON) 開始")
    try:
        while True:
            dist = get_distance()
            print(f"距離: {dist} cm")

            # 1. LEDの更新
            update_leds(dist)

            # ---------------------------------------------------------
            # 2. ブザー警報のロジック (10cm 未満の場合)
            # ---------------------------------------------------------
            if 0 < dist < 10:
                # 距離が 0cm〜10cm の間だけここに入ります
                print("【危険】10cm未満！ブザーON")
                
                # S8550(PNP)トランジスタの場合、LOWでONになることが多いです
                # もし鳴らない場合は、ここを GPIO.HIGH に変えてみてください
                GPIO.output(BUZZER_PIN, GPIO.LOW) 
                
            else:
                # 10cm 以上の時は音を消す
                GPIO.output(BUZZER_PIN, GPIO.HIGH) 

            time.sleep(0.5)

    except KeyboardInterrupt:
        print("プログラム停止")
        GPIO.output(LED_PINS, GPIO.HIGH) 
        GPIO.output(BUZZER_PIN, GPIO.HIGH) # ブザーを止める
        GPIO.cleanup()

if __name__ == '__main__':
    setup()
    loop()


