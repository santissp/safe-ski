# Safe Ski

A chairlift unloading signal designed and built by our four-person Cornerstone of
Engineering team at Northeastern University in Fall 2026.

The idea came from a problem we had seen while skiing: it can be difficult for
beginners to know exactly when to get ready and when to unload. We wanted to
give riders a clear visual cue based on the position of the chair.

Our prototype used two ultrasonic sensors, two Raspberry Pi Pico boards and an
RGB LED inside a laser-cut plywood and acrylic enclosure.

<img src="https://github.com/user-attachments/assets/779a776d-e9a8-4ef9-a620-3998bd0b9112" width="360" alt="Safe Ski final plywood and acrylic enclosure showing its red LED signal" />

*Original photograph of the team prototype in the red state.*

## How it works

| Signal | Meaning |
| --- | --- |
| Red | Wait |
| Yellow | Prepare to unload |
| Green | Unload (prototype signal) |

```mermaid
flowchart LR
    A[Chair approaches] --> B[Upstream sensor detects chair]
    B --> C[Yellow: prepare]
    C --> D[Downstream sensor detects chair]
    D --> E[Green: unload]
```

## Project files

- [Problem and research](design/problem-and-research.md)
- [Concept selection and decision matrix](design/decision-matrix.md)
- [CAD and mechanical design](design/mechanical-design.md)
- [Electronics and sensor setup](hardware/electronics.md)
- [MicroPython code and signal logic](firmware/README.md)
- [Budget and project timeline](project/budget-and-timeline.md)
- [Demonstration, limitations and next steps](results/testing-and-reflection.md)

## Final prototype

We progressed from a cardboard concept to a laser-cut enclosure with a
working classroom electronics demonstration. We presented the design at the
course Expo. Our materials spreadsheet recorded $24.36 spent out of the $40
project budget, excluding any unlisted kit costs.

This is a classroom prototype, not a certified chairlift safety system or
evidence that the design reduces accidents. It was not installed or tested on
a real lift. The repository is organized from our team's design report; the
visible firmware excerpt is preserved, but its opening lines were not included
in the report.

## Team

Completed as a four-person engineering team, including Santi Sierra.
