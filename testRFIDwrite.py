# write
from mfrc522 import SimpleMFRC522
import RPi.GPIO as GPIO

reader = SimpleMFRC522() #モジュール内で【GPIO.setmode(GPIO.BOARD)】定義済 

def main():
    while True:
        text = input('Please write new data-->')
        print("Please place the card to complete writing")
        reader.write(text)   #情報の書き込み
        print("Data writing is complete")

if __name__ == '__main__':
    try:
        main()
    # When 'Ctrl+C' is pressed, the program destroy() will be  executed.
    except KeyboardInterrupt:
        GPIO.cleanup()