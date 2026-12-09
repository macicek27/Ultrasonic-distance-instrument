"""Compare two HC-SR04 sensors connected at the same time.

Upload config.py and hcsr04.py to the Pico, then run this file.
main.py is not used and does not have to be changed.

Wiring: sensor 1 as usual (pins from config.py), sensor 2 on the pins below.
Each sensor needs its OWN voltage divider on ECHO (ECHO is 5 V)!

Both sensors must point in the same direction at a large flat obstacle, with
the front faces of their metal cylinders aligned. Set REAL_CM to the distance
measured with a ruler from these front faces.
"""
from time import sleep_ms
from machine import Pin
import config
from hcsr04 import HCSR04

REAL_CM = 30      # real distance measured with a ruler
SAMPLES = 30      # number of measurements of each sensor
GAP_MS = 60       # pause between the sensors, so they do not hear each other

TRIG2_PIN = 12    # GP12
ECHO2_PIN = 13    # GP13 - via its own voltage divider!

# keep the relay off during the test
Pin(config.RELAY_PIN, Pin.OUT, value=1 if config.RELAY_ACTIVE_LOW else 0)

# raw values, no calibration
sensors = (HCSR04(config.TRIG_PIN, config.ECHO_PIN), HCSR04(TRIG2_PIN, ECHO2_PIN))
results = ([], [])


def fmt(cm, status):
    return status if cm is None else "%.1f cm" % cm


for i in range(SAMPLES):
    line = []
    for sensor, values in zip(sensors, results):
        cm = sensor.distance_cm()
        if cm is not None:
            values.append(cm)
        line.append(fmt(cm, sensor.status))
        sleep_ms(GAP_MS)
    print(i, " sensor 1:", line[0], "  sensor 2:", line[1])

print()
print("real distance: %d cm" % REAL_CM)
for number, values in enumerate(results, 1):
    if values:
        mean = sum(values) / len(values)
        print("sensor %d  valid %d/%d  min %.1f  max %.1f  mean %.1f cm  (error %+.1f cm)" % (
            number, len(values), SAMPLES, min(values), max(values), mean, mean - REAL_CM))
    else:
        print("sensor %d  no valid measurement, status: %s" % (number, sensors[number - 1].status))
