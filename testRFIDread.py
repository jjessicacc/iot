# read
import time
from mfrc522 import SimpleMFRC522
import RPi.GPIO as GPIO

reader = SimpleMFRC522() #モジュール内で【GPIO.setmode(GPIO.BOARD)】定義済 

def main():
    while True:
        print("Reading...Please place the card...")
        id, text = reader.read() #IDと情報の読み取り
        print("ID: %s\nText: %s" % (id,text))
        time.sleep(3)

if __name__ == '__main__':
    try:
        main()
    # When 'Ctrl+C' is pressed, the program destroy() will be  executed.
    except KeyboardInterrupt:
        GPIO.cleanup()