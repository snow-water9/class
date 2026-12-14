import _thread
import time
from machine import Pin
def func():
        LEDS=[Pin(10,Pin.OUT),Pin(41,Pin.OUT),Pin(42,Pin.OUT)]
        while True:
            for LED in LEDS:
                LED.value(1)
                time.sleep(1)
            for LED in LEDS:
                LED.value(0)
                time.sleep(1)
_thread.start_new_thread(func,())

while True:
    pass
