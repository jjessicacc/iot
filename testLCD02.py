import smbus2 as smbus
import time

# Set constants
BUS = smbus.SMBus(1)
LCD_ADDR = 0x27
TW = 0.001 # pulse with for enable

# Write 4bits
def write_4bits(bits):
    buf = (bits & 0xF) << 4
    # 0xC: BL=1, E=1, R/W=0, RS=0
    BUS.write_byte(LCD_ADDR, buf | 0x0C)
    time.sleep(TW)
    # 0xFB: 1011 -> only E=0
    BUS.write_byte(LCD_ADDR, buf & 0xFB)

# Write one byte command by dividing higher and lower 4bits
def write_byte(command, is_command):
    lower_bits = 0x0C if is_command else 0x0D
    # Write higher bits
    buf = command & 0xF0 | lower_bits
    BUS.write_byte(LCD_ADDR, buf)
    time.sleep(TW)
    BUS.write_byte(LCD_ADDR, buf & 0xFB)
    # Write lower bits    
    buf = ((command & 0xF) << 4) | lower_bits
    BUS.write_byte(LCD_ADDR, buf)
    time.sleep(TW)
    BUS.write_byte(LCD_ADDR, buf & 0xFB)

# Write a character to specified addres
def write_char(char, addr=None):
    # Set address if specified
    if addr:
        write_byte(0x80 | (addr & 0xFF), is_command=True)
    # Write character to current addres
    write_byte(char, is_command=False)

# Set 8bit mode initially
write_4bits(0x3)
time.sleep(0.005)
write_4bits(0x3)
time.sleep(0.001)
write_4bits(0x3)
# Set 4bit mode
write_4bits(0x2)

# Commands
# Function set: 001(DL)|NFxx
# DL=0(4bit mode), N=1(2 lines), F=0(5x8 font)
write_byte(0x28, is_command=True)
# Display ON/OFF: 0000|1DCB
# D=1(display ON), C=0(Cursor OFF), B=0(Blink OFF)
write_byte(0x0C, is_command=True)
# Clear Display: 0000|0001
write_byte(0x01, is_command=True)

#文字表示
#1行目：アルファベット
write_char(0x41, 0x00)   #A
write_char(0x42)         #B
write_char(0x43)         #C
write_char(0x44)         #D
write_char(0x45)         #E

#2行目：カナ
write_char(0xB1, 0x40)   #ｱ
write_char(0xB2)         #ｲ
write_char(0xB3)         #ｳ
write_char(0xB4)         #ｴ
write_char(0xB5)         #ｵ
write_char(0xB5)