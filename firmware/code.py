"""Four-button USB keyboard controller for a Raspberry Pi Pico.

Install CircuitPython and put the adafruit_hid folder in CIRCUITPY/lib.
Save this file as CIRCUITPY/code.py. Each normally open button connects
its GPIO pin to GND when pressed; the internal pull-up keeps it high otherwise.
"""

import time

import board
import digitalio
import usb_hid
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keycode import Keycode


# GPIO pin, keyboard key. These match the browser game's controls.
BUTTON_MAP = (
    (board.GP2, Keycode.A),  # Attack: tap
    (board.GP3, Keycode.S),  # Special: tap
    (board.GP4, Keycode.D),  # Dodge: tap
    (board.GP5, Keycode.F),  # Shield: hold
)

DEBOUNCE_SECONDS = 0.020  # Accept a change after 20 ms without bouncing.
POLL_SECONDS = 0.002     # Check all four buttons about every 2 ms.


class Button:
    """Track one button independently, including press and release bounce."""

    def __init__(self, pin, keycode):
        self.io = digitalio.DigitalInOut(pin)
        self.io.switch_to_input(pull=digitalio.Pull.UP)
        self.keycode = keycode
        self.raw_pressed = not self.io.value  # LOW means pressed.
        self.pressed = False
        self.changed_at = time.monotonic()

    def update(self, now):
        """Return True on a new press, False on release, or None if unchanged."""
        reading = not self.io.value

        if reading != self.raw_pressed:
            self.raw_pressed = reading
            self.changed_at = now

        if (self.raw_pressed != self.pressed
                and now - self.changed_at >= DEBOUNCE_SECONDS):
            self.pressed = self.raw_pressed
            return self.pressed

        return None


def main():
    keyboard = None
    buttons = []

    try:
        # Allow USB startup; Keyboard also waits for the host to be ready.
        time.sleep(0.5)
        keyboard = Keyboard(usb_hid.devices)
        keyboard.release_all()

        for pin, keycode in BUTTON_MAP:
            buttons.append(Button(pin, keycode))

        while True:
            now = time.monotonic()
            for button in buttons:
                changed = button.update(now)
                if changed is True:
                    keyboard.press(button.keycode)
                elif changed is False:
                    keyboard.release(button.keycode)

            # A held button stays held; do not repeatedly send press reports.
            time.sleep(POLL_SECONDS)

    finally:
        # Release held keys on Ctrl-C or an error, then free the GPIO pins.
        # The nested finally still frees pins if USB release itself fails.
        try:
            if keyboard is not None:
                keyboard.release_all()
        finally:
            for button in buttons:
                button.io.deinit()


if __name__ == "__main__":
    main()
