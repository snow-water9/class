from machine import Pin,PWM
import time
led_pins=[10,41,42]
led_duty=[0,512,1023]
while True:
    for duty in led_duty:
        for id in led_pins:
            pwm=PWM(Pin(id),duty)
            PWM.duty(1000)
            time.sleep(1)
