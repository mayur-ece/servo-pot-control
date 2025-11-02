
from machine import Pin, PWM, ADC
import time

pwm=PWM(Pin(15))
pwm.freq(50)# freq set to 50 Hz to get 20ms

pot = ADC(26)# for pot middle wire

def set_angle(angle):
    duty = int(2000+(angle/180)*6000)#from 0 to 65535 we are choosing 2000 to 8000
    pwm.duty_u16(duty)
    
    print(duty)
    
while True:
    pot_value = pot.read_u16()#it reads value from 0 to 65535 as pico is 16bit
    angle = int((pot_value/65535)*180)#it sets to an angle as we spin pot
    set_angle(angle)
    time.sleep(0.01)