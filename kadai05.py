import smbus2 as smbus
import time

# Set constants
BUS = smbus.SMBus(1)
LCD_ADDR = 0x27
TW = 0.001 # pulse width for enable

# ---- LCD Functions ----
def write_4bits(bits):
    buf = (bits & 0xF) << 4
    BUS.write_byte(LCD_ADDR, buf | 0x0C)
    time.sleep(TW)
    BUS.write_byte(LCD_ADDR, buf & 0xFB)

def write_byte(command, is_command):
    lower_bits = 0x0C if is_command else 0x0D

    # high nibble
    buf = (command & 0xF0) | lower_bits
    BUS.write_byte(LCD_ADDR, buf)
    time.sleep(TW)
    BUS.write_byte(LCD_ADDR, buf & 0xFB)

    # low nibble
    buf = ((command & 0x0F) << 4) | lower_bits
    BUS.write_byte(LCD_ADDR, buf)
    time.sleep(TW)
    BUS.write_byte(LCD_ADDR, buf & 0xFB)

def write_char(char, addr=None):
    if addr is not None:
        write_byte(0x80 | (addr & 0xFF), True)
    write_byte(char, False)

# ---- LCD Initialize ----
write_4bits(0x3); time.sleep(0.005)
write_4bits(0x3); time.sleep(0.001)
write_4bits(0x3)
write_4bits(0x2)   # 4bit mode

write_byte(0x28, True)
write_byte(0x0C, True)
write_byte(0x01, True)
time.sleep(0.01)

# ---- 入力して表示 ----
write_char(0x01)

#  1行目入力
line1 = input("1行目入力-->")

#  2行目入力
line2 = input("2行目入力-->")

# ---- 1行目表示 (addr: 0x00～0x0F) ----

addr = 0x00
for ch in line1[:16]:     # 最大16文字
    write_char(ord(ch), addr)
    addr += 1

# ---- 2行目表示 (addr: 0x40～0x4F) ----
addr = 0x40
for ch in line2[:16]:     # 最大16文字
    write_char(ord(ch), addr)
    addr += 1

