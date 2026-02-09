import RPi.GPIO as GPIO
import time

# --- 設定 Pin 位 ---
# Red 接 GPIO 18
# Green 接 GPIO 27 (代表題目中的「青」)
# PIR 接 GPIO 17
ledPins = {'Red': 18, 'Green': 27}
pirPin = 17

def setup():
    global p_R, p_G
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(pirPin, GPIO.IN)
    
    # 設定 LED Pin 為輸出模式
    for i in ledPins:
        GPIO.setup(ledPins[i], GPIO.OUT, initial=GPIO.HIGH)

    # 設定 PWM (頻率 2000Hz)
    p_R = GPIO.PWM(ledPins['Red'], 2000)
    p_G = GPIO.PWM(ledPins['Green'], 2000)

    # 初始值為 0
    p_R.start(0)
    p_G.start(0)

# 數值映射
def MAP(x, in_min, in_max, out_min, out_max):
    return (x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min

# 設定顏色函數 (輸入 Hex 顏色碼)
def setColor(color):
    # 提取紅色同綠色數值
    R_val = (color & 0xFF0000) >> 16
    G_val = (color & 0x00FF00) >> 8
    
    # 轉換數值 0-255 到 0-100
    R_val = MAP(R_val, 0, 255, 0, 100)
    G_val = MAP(G_val, 0, 255, 0, 100)

    # 改變亮度
    p_R.ChangeDutyCycle(R_val)
    p_G.ChangeDutyCycle(G_val)

def loop():
    # 定義顏色
    COLOR_RED   = 0xFF0000 # 紅色
    COLOR_GREEN = 0x00FF00 # 青色 (綠色)
    COLOR_OFF   = 0x000000 # 熄燈

    # 初始狀態：紅燈 (等待感應)
    setColor(COLOR_RED)
    print("系統準備好：紅燈中...")

    while True:
        pir_val = GPIO.input(pirPin)
        
        # 1. 赤外線センサーが反応したら (感應到有人)
        if pir_val == GPIO.HIGH:
            print("【感應到人】執行課題邏輯...")

            # -------------------------------------------------
            # 1. 赤から青に (由紅轉青)
            # -------------------------------------------------
            setColor(COLOR_GREEN)
            print("步驟1: 轉青燈")

            # -------------------------------------------------
            # 2. 15秒待機する (等待 15秒)
            # -------------------------------------------------
            print("步驟2: 維持 15秒...")
            time.sleep(15)

            # -------------------------------------------------
            # 4. 青が5秒間点滅（0.5秒サイクル）する
            # (5秒 / 0.5秒一次 = 閃 10次)
            # -------------------------------------------------
            print("步驟4: 青燈閃爍 5秒")
            for i in range(10):
                setColor(COLOR_OFF)   # 熄
                time.sleep(0.25)      # 等 0.25秒
                setColor(COLOR_GREEN) # 著
                time.sleep(0.25)      # 等 0.25秒 (加埋就係 0.5秒 cycle)

            # -------------------------------------------------
            # 5. 5秒たったら赤にする (閃完之後變紅燈)
            # -------------------------------------------------
            setColor(COLOR_RED)
            print("步驟5: 變返紅燈")

            # -------------------------------------------------
            # 6. 1に戻る（繰り返し）
            # (程式會自動返去 while True 開頭，保持紅燈)
            # -------------------------------------------------
            
            # 加少少緩衝，避免 Sensor 太敏感重複觸發
            time.sleep(1)
            print("--- 返回偵測模式 ---")

        else:
            # 無人時，保持紅燈
            setColor(COLOR_RED)
            time.sleep(0.1)

def destroy():
    p_R.stop()
    p_G.stop()
    GPIO.cleanup()

if __name__ == '__main__':
    setup()
    try:
        loop()
    except KeyboardInterrupt:
        destroy()


