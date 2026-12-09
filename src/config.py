"""Project configuration: pins, distance thresholds and task periods.

All pin numbers are defined only here; the other modules import them.
Every GPIO used is in the "Digital" section of the expansion board
(each pin has a D / 3V3 / GND triple).
"""

# --- HC-SR04 ultrasonic sensor (5 V supply from VBUS) -----------------------
#: GPIO of the sensor TRIG input (GP14).
TRIG_PIN = 14
#: GPIO of the sensor ECHO output (GP15). ECHO is 5 V, so it goes through
#: the resistor voltage divider!
ECHO_PIN = 15

# HC-SR04 calibration: real_distance = CAL_SCALE * measured + CAL_OFFSET_CM
#: Calibration multiplier passed to :class:`hcsr04.HCSR04` (1.0 = none).
CAL_SCALE = 1.0
#: Calibration offset in cm passed to :class:`hcsr04.HCSR04` (0.0 = none).
#: The ~5 cm offset from the first measurement was not confirmed by a
#: second measurement, so the correction is disabled.
CAL_OFFSET_CM = 0.0

# --- TM1637 4-digit display (3.3 V supply!) ---------------------------------
#: GPIO of the display CLK pin (GP16).
TM_CLK_PIN = 16
#: GPIO of the display DIO pin (GP17).
TM_DIO_PIN = 17
#: Display brightness 0-7.
TM_BRIGHTNESS = 4
#: ``True`` = our module has a colon (clock type), not decimal points;
#: the colon is used as the decimal separator.
TM_COLON = True

# --- RGB LED module (common cathode, resistors are on the module) -----------
#: GPIO of the red LED (GP18).
LED_R_PIN = 18
#: GPIO of the green LED (GP19).
LED_G_PIN = 19
#: GPIO of the blue LED (GP20).
LED_B_PIN = 20

# --- Relay module (3.3 V supply from 3V3(OUT)) ------------------------------
#: GPIO of the relay IN pin (GP21).
RELAY_PIN = 21
#: ``True`` = the relay module switches on at LOW level.
RELAY_ACTIVE_LOW = True

# --- Push button (to GND, internal pull-up) ---------------------------------
#: GPIO of the HOLD push button (GP22). The button connects the pin to GND,
#: the internal pull-up keeps it HIGH when released.
BUTTON_PIN = 22

# --- Distance thresholds (cm) -----------------------------------------------
#: Distance in cm from which the LED is green (>= 50 cm).
FAR_CM = 50
#: Distance in cm below which the LED is red and the relay is on (< 30 cm).
#: Between ``NEAR_CM`` and ``FAR_CM`` the LED is purple.
NEAR_CM = 30

# --- Task periods (ms) ------------------------------------------------------
#: Period of the distance measurement in ms (10x per second).
MEASURE_PERIOD_MS = 100
#: Period of the display refresh in ms (5x per second).
DISPLAY_PERIOD_MS = 200
#: Period of the button polling in ms (it also debounces the button).
BUTTON_PERIOD_MS = 20
