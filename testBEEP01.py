import RPi.GPIO as GPIO
import time
import sys

# Set #26 as buzzer pin
BeepPin = 26

def setup():
    # Set the GPIO modes to BCM Numbering
    GPIO.setmode(GPIO.BCM)
    # Set LedPin's mode to output,
    # and initial level to High(3.3v)
    GPIO.setup(BeepPin, GPIO.OUT, initial=GPIO.HIGH)

setup()

while True:
      try:
           print ('Buzzer On')
           GPIO.output(BeepPin, GPIO.LOW)    # Buzzer on (Beep)
           time.sleep(0.1)
               
           print ('Buzzer Off')
           GPIO.output(BeepPin, GPIO.HIGH)   # Buzzer off
           time.sleep(0.1)

      except KeyboardInterrupt:              # When 'Ctrl+C' is pressed, the program
           GPIO.output(BeepPin, GPIO.HIGH)
           GPIO.cleanup()
           sys.exit()