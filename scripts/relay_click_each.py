import time, RPi.GPIO as GPIO

PINS=[18,23,24,25]
ACTIVE_HIGH=True          # LEDs OFF idle, ON when firing (your board)
DELAY_BETWEEN=30          # seconds between clicks

GPIO.setmode(GPIO.BCM)
OFF = (GPIO.LOW if ACTIVE_HIGH else GPIO.HIGH)
ON  = (GPIO.HIGH if ACTIVE_HIGH else GPIO.LOW)

for p in PINS:
    GPIO.setup(p, GPIO.OUT, initial=OFF)

try:
    for p in PINS:
        print(f"Click GPIO {p}")
        GPIO.output(p, ON);  time.sleep(1.0)
        GPIO.output(p, OFF)
        print(f"Waiting {DELAY_BETWEEN}s")
        time.sleep(DELAY_BETWEEN)
finally:
    for p in PINS:
        GPIO.output(p, OFF)
    GPIO.cleanup()
