from machine import UART
uart=UART(1,115200,rx=12,tx=11)
uart.write('Hello Olstudio!')


while True:
    if uart.any():
        text=uart.read(128)
        print(text)
