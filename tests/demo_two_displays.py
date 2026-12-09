"""Demo: two HC-SR04 sensors and two TM1637 displays.

Upload config.py, hcsr04.py and tm1637.py to the Pico, then run this file.
main.py is not used and does not have to be changed.

Display 1 shows sensor 1, display 2 shows sensor 2. At the start display 1
shows 1111 and display 2 shows 2222, so the wiring can be checked first.
If sensor 2 is not connected, display 2 shows Err and the rest still works.

Display 2 wiring: CLK GP2, DIO GP3, 5V pin to 3V3 (not 5 V!), GND to GND.
Stop the program with Ctrl+C in the terminal.
"""
from time import sleep_ms, ticks_ms, ticks_diff
from machine import Pin
import config
from hcsr04 import HCSR04, STATUS_ERROR
from tm1637 import TM1637

# second sensor and second display (all pins are in the "Digital" section)
TRIG2_PIN = 12     # GP12
ECHO2_PIN = 13     # GP13 - via its own voltage divider!
CLK2_PIN = 2       # GP2
DIO2_PIN = 3       # GP3

GAP_MS = 60        # pause between the sensors, so they do not hear each other
WINDOW = 5         # the median is calculated from the last 5 measurements
LOG_MS = 1000      # print to the console once per second


class Channel:
    """One sensor with its own display and median filter."""

    def __init__(self, sensor, display):
        self.sensor = sensor
        self.display = display
        self.last = []         # last measurements, None = invalid
        self.value = None      # filtered distance in cm, None = not valid

    def update(self):
        """Measure once, filter the value and show it on the display."""
        self.last.append(self.sensor.distance_cm())
        if len(self.last) > WINDOW:
            self.last.pop(0)

        # the median ignores single wrong measurements
        valid = sorted([cm for cm in self.last if cm is not None])
        if len(valid) > WINDOW // 2:
            self.value = valid[len(valid) // 2]
            self.display.show_decimal(self.value, 1, colon=config.TM_COLON)
        else:
            self.value = None
            if self.sensor.status == STATUS_ERROR:
                self.display.show_error()      # sensor does not respond
            else:
                self.display.show_dashes()     # nothing in range

    def text(self):
        """Return the value as text for the console."""
        return self.sensor.status if self.value is None else "%.1f cm" % self.value


# keep the relay off during the demo
Pin(config.RELAY_PIN, Pin.OUT, value=1 if config.RELAY_ACTIVE_LOW else 0)

ch1 = Channel(HCSR04(config.TRIG_PIN, config.ECHO_PIN),
              TM1637(config.TM_CLK_PIN, config.TM_DIO_PIN, config.TM_BRIGHTNESS))
ch2 = Channel(HCSR04(TRIG2_PIN, ECHO2_PIN),
              TM1637(CLK2_PIN, DIO2_PIN, config.TM_BRIGHTNESS))

print("display test: 1111 on display 1, 2222 on display 2")
ch1.display.show_number(1111)
ch2.display.show_number(2222)
sleep_ms(3000)

last_log = ticks_ms()
try:
    while True:
        for channel in (ch1, ch2):
            channel.update()
            sleep_ms(GAP_MS)

        if ticks_diff(ticks_ms(), last_log) >= LOG_MS:
            last_log = ticks_ms()
            line = "sensor 1: %s   sensor 2: %s" % (ch1.text(), ch2.text())
            if ch1.value is not None and ch2.value is not None:
                line += "   difference: %.1f cm" % abs(ch1.value - ch2.value)
            print(line)
except KeyboardInterrupt:
    print("stopped")
finally:
    ch1.display.clear()
    ch2.display.clear()
