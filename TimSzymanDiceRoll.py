import time
import random
from gpiozero import LED, Button

led0=LED(23)
led1=LED(24)
led2=LED(16)
led3=LED(20)
led4=LED(25)
led5=LED(21)
led6=LED(26)
pushButton = Button(19)

def main():
    try:
        while True:
            print("Press the button to roll the dice.")
            number = generateNumber()
            displayNumber(number)
    except KeyboardInterrupt:
        print("Exiting program.")
        
def generateNumber():
    pushButton.wait_for_press()
    time.sleep(0.030)
    throw = random.randint(1,6)
    print (f"Dice rolled: {throw}")
    return throw

def displayNumber(number):
    ledsOff()
    
    if number ==1:
        led6.on()
        
    elif number == 2:
        led0.on(); led3.on()
        
    elif number == 3:
        led0.on(); led3.on(); led6.on()
        
    elif number == 4:
        led0.on(); led1.on(); led5.on(); led3.on()
        
    elif number == 5:
        led0.on(); led1.on(); led5.on(); led3.on(); led6.on()
        
    elif number == 6:
        led0.on(); led1.on(); led5.on(); led3.on(); led4.on(); led2.on()
        
    time.sleep(1)
    ledsOff()
    
def ledsOff():
    led0.off()
    led1.off()
    led2.off()
    led3.off()
    led4.off()
    led5.off()
    led6.off()
    
if __name__ == "__main__":
    main()