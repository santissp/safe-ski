# Electronics

The original prototype used:

| Component | Quantity |
| --- | ---: |
| Raspberry Pi Pico kits | 2 |
| Ultrasonic sensors | 2 |
| RGB LED ring | 1 |
| Breadboards and extension wires | As needed |
| Laser-cut plywood/acrylic housing | 1 |

We initially planned to use one sensor and switch the light directly from
red to green. We changed to two sensors to give riders a preparation stage
and to simulate a longer approach to the unload point.

<img src="https://github.com/user-attachments/assets/e49e9644-60ca-469b-8b9b-cf6e75cedc3f" width="680" alt="Original prototype hardware with two Raspberry Pi Pico breadboards, ultrasonic sensors, LED and extension wiring" />

*Original photograph of the two connected breadboards.*

## Signal logic

```mermaid
flowchart TD
    S2[Ultrasonic sensor 2: upstream] --> P[Detection and signal logic]
    S1[Ultrasonic sensor 1: downstream] --> P
    P --> R[RGB NeoPixel output]
    R --> LED[Visible red / yellow / green]
```

This is a functional diagram, not an electrical wiring schematic.

The appendix uses the following GPIO assignments for the visible code.
Physical sensor order is based on the signal behavior in that code.

| Component | Pico GPIO in appendix |
| --- | --- |
| Sensor 1 trigger | GP3 |
| Sensor 1 echo | GP2 |
| Sensor 2 trigger | GP5 |
| Sensor 2 echo | GP4 |
| NeoPixel signal | GP0 |

The report includes photographs of two breadboards linked by extension
wires. It does not provide a complete pin-level, power-supply and inter-board
wiring schematic. Do not use this table alone as assembly instructions.

See [the firmware notes](../firmware/README.md) for the detection logic.
