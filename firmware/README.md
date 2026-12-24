# MicroPython firmware

The code shown in our report was written for Raspberry Pi Pico using
MicroPython and the NeoPixel library. We used Thonny to work with the
electronics.

The [appendix excerpt](appendix_excerpt.py) is transcribed from the screenshots
of lines 9-76 in our design report. Lines 1-8, including any imports and the
definition of `DETECT_DISTANCE_CM`, are not visible. I have not guessed
the missing code or claimed that this excerpt is a complete runnable program.

## How the code works

- An ultrasonic trigger pulse is emitted, then the echo duration is measured.
- Distance is calculated using the speed of sound and the round-trip time.
- Sensor 2 (the upstream sensor) latches the yellow state when an object is
  detected.
- Sensor 1 (downstream) has priority: detection clears the latch and changes
  the light to green.
- If neither sensor detects an object and the yellow state is not latched,
  the default color is red.
- A delay separates the two sensor readings to reduce interference between
  their echoes.

```mermaid
stateDiagram-v2
    [*] --> Red
    Red --> Yellow: sensor 2 detects
    Yellow --> Yellow: yellow latched
    Yellow --> Green: sensor 1 detects
    Red --> Green: sensor 1 detects
    Green --> Red: neither detects
    Green --> Yellow: sensor 2 detects
    Green --> Green: sensor 1 detects
```

The state diagram describes the behavior visible in the appendix. It has not
been tested independently against the original hardware.

## Sources credited in the design report

- Fyelic-micropython GitHub: Circuit 12, RGB LED Strip (Caroline Vooss);
  Circuit 8, Ultrasonic Distance Sensor (Maggie Lee).
- Adafruit Learning System.
- Claude.com.

This classroom code is not appropriate for controlling a real passenger
ropeway or safety-critical signal.
