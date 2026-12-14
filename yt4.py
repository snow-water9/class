import _thread,time
from machine import UART
def ck(uart):
    uart=UART(1,115200,rx=12,tx=11)
    uart.write('Hello Olstudio!')  
    while True:                    
        if uart.any():             
            text=uart.read(128)    
            print(text)
_thread.start_new_thread(ck,())


import bluetooth,ble_simple_peripheral,time
from machine import Pin,PWM
def Servo(name,angle):
    names=[pad1,pad2]
    for name in names:
        if name=='pad1':
            pad1=PWM(Pin(9),freq=50,duty=0)
            pad1.duty(int(((angle+90)*2/180+0.5)/20*1023))
        elif name=='pad2':
            pad2=PWM(Pin(21),freq=50,duty=0)
            pad2.duty(int(((angle+90)*2/180+0.5)/20*1023))
ble=bluetooth.BLE()                                    
p=ble_simple_peripheral.BLESimplePeripheral(ble,name='walnutPi')
def on_rx(text):
    global pad1,pad2
    print("RX:",text) 
    MAP=text.decode().strip()
    MAP={
        '方向':('pad1',+1),
        '箭头':('pad2',+1),
    }
    ang={'pad1':90,'pad2':90}
    step=2
    pressed=set()

    while True:
        for key in pressed:
            if key in MAP:
                name,sign=MAP[key]
                ang[name]=sign*step
        Servo(pad1,ang['pad1'])
        Servo(pad2,ang['pad2'])
        time.sleep_ms(50)
        p.send("I got:")
        p.send(text)
p.on_write(on_rx)
