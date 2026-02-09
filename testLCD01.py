import smbus2 as smbus
import time

# Set constants
BUS = smbus.SMBus(1)
LCD_ADDR = 0x27
TW = 0.001 # pulse with for enable

# Write 4bits
def write_4bits(bits):
    buf = bits << 4
    # 0xC: BL=1, E=1, R/W=0, RS=0
    BUS.write_byte(LCD_ADDR, buf | 0x0C)
    time.sleep(TW)
    # 0xFB: 1011 -> only E=0
    BUS.write_byte(LCD_ADDR, buf & 0xFB)

# Write one byte command by dividing higher and lower 4bits
def write_command(command):
    # Write higher bits
    buf = command & 0xF0 | 0x0C
    BUS.write_byte(LCD_ADDR, buf)
    time.sleep(TW)
    BUS.write_byte(LCD_ADDR, buf & 0xFB)
    # Write lower bits    
    buf = (command << 4) | 0x0C
    BUS.write_byte(LCD_ADDR, buf)
    time.sleep(TW)
    BUS.write_byte(LCD_ADDR, buf & 0xFB)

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
# DL=0(4bit mode)
# N=1(2 lines)
# F=0(5x8 font)
write_command(0x28)
time.sleep(0.002)
# Display ON/OFF: 0000|1DCB
# D=1(display ON)
# C=1(Cursor ON)
# B=1(Blink ON)
write_command(0x0F)
time.sleep(0.002)
# Clear Display: 0000|0001
write_command(0x01)
time.sleep(0.002)