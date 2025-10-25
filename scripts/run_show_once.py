import os, time, RPi.GPIO as GPIO, random

PINS=[18,23,24,25]                 # CH1..CH4
ACTIVE_HIGH=True                   # your board behavior
FIRE_SEC=float(os.getenv("FIRE_SEC","0.3"))
GAP_SEC=float(os.getenv("GAP_SEC","10"))
RANDOMIZE=(os.getenv("RANDOMIZE","0")=="1")

GPIO.setmode(GPIO.BCM)
OFF=(GPIO.LOW if ACTIVE_HIGH else GPIO.HIGH)
ON =(GPIO.HIGH if ACTIVE_HIGH else GPIO.LOW)

for p in PINS:
    GPIO.setup(p, GPIO.OUT, initial=OFF)

try:
    order=PINS[:]
    if RANDOMIZE:
        random.shuffle(order)
    for p in order:
        print(f"Firing GPIO {p} for {FIRE_SEC}s, then waiting {GAP_SEC}s")
        GPIO.output(p, ON);  time.sleep(FIRE_SEC)
        GPIO.output(p, OFF); time.sleep(GAP_SEC)
    print("Show complete. Exiting.")
finally:
    for p in PINS:
        GPIO.output(p, OFF)
    GPIO.cleanup()
