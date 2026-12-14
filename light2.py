from machine import Pin
import time
LED=Pin(46,Pin.OUT)
LED.value(1)
time.sleep(0.5)  
LED.value(0)
