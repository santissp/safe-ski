# Mechanical design and fabrication

## Prototype 1: cardboard

We made an initial cardboard model to see how the buzzer and light could fit
on the same base. It was an untested concept model. After getting feedback,
we dropped the buzzer and focused on a single visual signal.

## Prototype 2: laser-cut enclosure

We modeled the enclosure in AutoCAD and cut the plywood panels and acrylic
using a laser cutter. We assembled the panels with hot glue, leaving one side
open so we could access the electronics. The circular acrylic opening allowed
the light to be visible outside the box.

The orthographic box drawing in the report records the following dimensions.
The drawing shows a 1:1 scale but does not explicitly label the units.

| Dimension | Drawing value |
| --- | ---: |
| Width | 5.0000 |
| Depth | 5.2500 |
| Height | 10.0000 |
| Circular opening diameter | 4.0000 |

<img src="https://github.com/user-attachments/assets/e557946d-2e7f-449d-86d3-227d6ceb8127" width="680" alt="Original AutoCAD front and side views with 4.0000 circular opening, 5.2500 depth and 10.0000 height" />

*Detail from the original orthographic drawing, showing the enclosure front and side.*

## Final assembly

We integrated the light enclosure with the ultrasonic sensor setup using
breadboards and extension wires. We selected the LED ring rather than an LED
string because it gave a more visible light during the demonstration.

The overall AutoCAD drawing's notes describe two breadboards connected to
one Pico, while the final report narrative, photos and parts list describe two
Pico boards. The final implementation described here follows those latter
sources.

Plywood and acrylic worked for the indoor demonstration but were not
evaluated for cold, wind, snow or long-term outdoor use.
