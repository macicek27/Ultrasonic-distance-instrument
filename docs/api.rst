Component classes (API)
=======================

Each hardware component has its own driver class in ``src/``. The classes
only need the GPIO numbers, so they can be reused in other projects. All pin
numbers of this project are in :mod:`config`.

.. list-table:: Overview
   :header-rows: 1

   * - Component
     - Class
     - Methods
   * - HC-SR04 ultrasonic sensor
     - :class:`hcsr04.HCSR04`
     - :meth:`~hcsr04.HCSR04.distance_cm`
   * - TM1637 4-digit display
     - :class:`tm1637.TM1637`
     - :meth:`~tm1637.TM1637.show_number`, :meth:`~tm1637.TM1637.show_decimal`,
       :meth:`~tm1637.TM1637.show_dashes`, :meth:`~tm1637.TM1637.show_error`,
       :meth:`~tm1637.TM1637.clear`, :meth:`~tm1637.TM1637.show_segments`
   * - RGB LED module
     - :class:`rgb_led.RgbLed`
     - :meth:`~rgb_led.RgbLed.set`, :meth:`~rgb_led.RgbLed.off`
   * - Relay module
     - :class:`relay.Relay`
     - :meth:`~relay.Relay.on`, :meth:`~relay.Relay.off`

HC-SR04 ultrasonic sensor
-------------------------

.. automodule:: hcsr04

.. autodata:: hcsr04.STATUS_OK
.. autodata:: hcsr04.STATUS_OUT_OF_RANGE
.. autodata:: hcsr04.STATUS_ERROR

.. autoclass:: hcsr04.HCSR04
   :members:

TM1637 4-digit display
----------------------

.. automodule:: tm1637

.. autoclass:: tm1637.TM1637
   :members:

   .. rubric:: Internal methods (communication protocol)

   .. automethod:: _show_with_colon
   .. automethod:: _start
   .. automethod:: _stop
   .. automethod:: _write_byte
   .. automethod:: _command

RGB LED module
--------------

.. automodule:: rgb_led

.. autodata:: rgb_led.OFF
.. autodata:: rgb_led.GREEN
.. autodata:: rgb_led.PURPLE
.. autodata:: rgb_led.RED
.. autodata:: rgb_led.BLUE

.. autoclass:: rgb_led.RgbLed
   :members:

Relay module
------------

.. automodule:: relay

.. autoclass:: relay.Relay
   :members:
