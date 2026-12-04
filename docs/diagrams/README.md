# Four-button Raspberry Pi Pico diagrams

Two editable Excalidraw drawings document the button wiring and a simple cardboard or plastic enclosure.

## Wiring

| Button | GPIO signal | Pico physical pin | Second button contact |
| --- | --- | --- | --- |
| 1 — blue | GP2 | 4 | Common GND |
| 2 — teal | GP3 | 5 | Common GND |
| 3 — orange | GP4 | 6 | Common GND |
| 4 — purple | GP5 | 7 | Common GND |

All four ground wires join a common ground connection to **Pico physical pin 8**. Each button has a separate GPIO signal wire. Pressing a normally open momentary button connects that GPIO to ground.

The diagram shows only the selected Pico pins. On the actual Pico, with the component side facing you and USB at the top, these pins are on the left header.

![Four-button Pico wiring](pico-button-wiring.png)

### Input configuration

Enable the internal pull-up resistor for each input. A released button reads `1`; a pressed button reads `0`.

```python
from machine import Pin

button_1 = Pin(2, Pin.IN, Pin.PULL_UP)
button_2 = Pin(3, Pin.IN, Pin.PULL_UP)
button_3 = Pin(4, Pin.IN, Pin.PULL_UP)
button_4 = Pin(5, Pin.IN, Pin.PULL_UP)
```

For a four-leg tactile switch, use contacts from different internally connected pairs; the two wires must be connected only when the button is pressed. The correct legs depend on the switch model and its terminal arrangement.

## Enclosure layout

The lid uses a **2 × 2 arrangement**: buttons 1 and 2 across the top row, buttons 3 and 4 across the bottom row. Numbers and colours match the wiring diagram. The cutaway shows the button tops through the lid, room for wiring, the Pico secured inside, and a USB cable opening. This is a concept sketch, not a dimensioned fabrication drawing.

![Four-button enclosure layout](pico-button-box-layout.png)

## Included files

| File | Purpose |
| --- | --- |
| `pico-button-wiring-screenshot.jpg` | Screenshot of the wiring drawing in Excalidraw |
| `pico-button-box-layout-screenshot.jpg` | Screenshot of the enclosure drawing in Excalidraw |
| `pico-button-wiring.png` | High-resolution wiring image without editor controls |
| `pico-button-box-layout.png` | High-resolution enclosure image without editor controls |
| `pico-button-wiring.excalidraw` | Editable wiring drawing |
| `pico-button-box-layout.excalidraw` | Editable enclosure drawing |

Open either `.excalidraw` file in [Excalidraw](https://excalidraw.com/) to edit its individual text, wires, and shapes.

## Repository placement

This `docs/diagrams/` directory contains both screenshots, both clean PNG images, both editable drawings, and this README. No application code is required to view the diagrams on GitHub.

## References

- [Raspberry Pi — official Pico pinout](https://pip-assets.raspberrypi.com/categories/610-raspberry-pi-pico/documents/RP-008309-DS-1-Pico-R3-A4-Pinout.pdf)
- [MicroPython — RP2 pins and GPIO](https://micropython.org/resources/docs/en/latest/rp2/quickref.html#pins-and-gpio)
- [Raspberry Pi — example of a button connected to ground with an internal pull-up](https://github.com/raspberrypi/pico-examples/blob/master/gpio/hello_7segment/hello_7segment.c)
