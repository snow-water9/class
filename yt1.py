from machine import Pin,PWM
import time
import math
class rudder:
    def __init__(self,pin,min_us,max_us,max_angle,angle,freq):
        self.pin=pin
        self.main_us=min_us
        self.max_us=max_us
        self.max_angle=max_angle
        self.angle=angle
        self.freq=freq




    def Servo(self,angle):
        S=PWM(Pin(self.pin),freq=50,futy=0)
        S.duty(int(((angle+90)*2/180+0.5)/20*1023))


    def limit_angle(self,angle):
        if angle>self.max.angle:
            angle=self.max.angle
        elif angle<self.min_angle:
            angle=self.min_angle
    
    def reverse_angle(self,angle):
        S1=PWM(Pin(self.pin),freq=50,duty=0)
        S1.duty(int(((angle+90)*2/180+0.5)/20*1023))
        if angle>self.max.angle:  
            angle=self.max.angle  
        elif angle<self.min_angle:
            angle=self.min_angle  
        return angle


    def write_us(self, us):
        if us == 0:
            self.pwm.duty(0)
            return
        us = min(self.max_us, max(self.min_us, us))
        duty = us * 1024 * self.freq // 1000000
        self.pwm.duty(duty)
 
    def write_angle(self, degrees=None, radians=None):
        if degrees is None:
            degrees = math.degrees(radians)
        degrees = degrees % 360
        total_range = self.max_us - self.min_us
        us = self.min_us + total_range * degrees // self.angle
        self.write_us(us)


    def speed(self,angle):
        S1=PWM(Pin(self.pin),freq=50,duty=0)
        ang={"S1":90}
        ang["S1"]+=2


    def cheek(self,angle):
        S1=PWM(Pin(self.pin),freq=50,duty=0)
        ang={"S1":90}                       
        ang["S1"]+=2
        set_angle("S1",ang["S1"])
        print(ang.get("S1"))                       
