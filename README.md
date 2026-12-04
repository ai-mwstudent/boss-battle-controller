# COREBREAKER: four-button boss-battle controller

A small, offline arcade demo for a Raspberry Pi Pico and four momentary arcade buttons.

## The two scripts

| File | Runs on | What it does |
| --- | --- | --- |
| `firmware/code.py` | Raspberry Pi Pico running CircuitPython | Reads four debounced buttons and sends USB keyboard press/release events. |
| `game/boss_battle.html` | Your computer's web browser | Runs the complete game: graphics, health bars, attacks, defence, boss phases, and replay. |

The game is a single HTML file with its JavaScript and CSS included. It needs no Python installation on the computer, package manager, account, Internet connection, or downloaded art/sound assets. You can test it with a normal keyboard before the physical controller is finished.

## 1. Try the game first

1. Extract the ZIP to a folder on your computer.
2. Open `game/boss_battle.html` in Chrome, Edge, or Firefox. On Windows, right-click the file and choose **Open with** if it opens in a text editor.
3. Click the game page, then press **A** or use the on-screen start button.
4. Tap **A**, **S**, and **D**; hold **F** to shield. The four on-screen controls also work with a mouse or touch.
5. Keep the game page focused while playing. Switching away pauses the game and clears held inputs.

## 2. Button wiring

Each normally open switch connects one GPIO to ground when pressed. The firmware enables the Pico's internal pull-up resistors, so external pull-up resistors are not required for this setup.

| Action | Key | GPIO | Physical Pico pin | Other switch contact |
| --- | --- | --- | --- | --- |
| Attack | A | GP2 | 4 | Common GND |
| Special | S | GP3 | 5 | Common GND |
| Dodge | D | GP4 | 6 | Common GND |
| Shield | F | GP5 | 7 | Common GND |

Join the four ground contacts to **GND, physical pin 8**. With the Pico's component side facing you and USB at the top, these pins are along the left header. If an arcade switch has terminals labelled `COM`, `NO`, and `NC`, use `COM` and `NO` for this normally open circuit.

## 3. Install CircuitPython on the Pico

These steps are for the original Raspberry Pi Pico. If your board is a Pico W or Pico 2, choose its exact board on the CircuitPython downloads site.

1. Download the **latest stable `.uf2`** for the original Pico from [CircuitPython's Pico page](https://circuitpython.org/board/raspberry_pi_pico/).
2. Unplug the Pico. Hold **BOOTSEL** while plugging it into your computer with a USB data cable, then release BOOTSEL.
3. A drive named **RPI-RP2** appears. Copy the downloaded `.uf2` file onto that drive.
4. The Pico restarts and a drive named **CIRCUITPY** appears.

Use CircuitPython for this firmware. A Pico currently running MicroPython needs the CircuitPython firmware installed first.

## 4. Add the keyboard library

1. Download the **Adafruit CircuitPython Library Bundle** from [circuitpython.org/libraries](https://circuitpython.org/libraries).
2. Choose the bundle matching the major version installed on the Pico. For example, use the **10.x** bundle for CircuitPython **10.x**. The board's `boot_out.txt` shows its installed version.
3. Extract the bundle and open its `lib` folder.
4. Copy the entire **`adafruit_hid`** folder into **`CIRCUITPY/lib/`**. Create `lib` if necessary.

`board`, `digitalio`, `time`, and `usb_hid` are supplied by the Pico's CircuitPython firmware. The extra library for this project is `adafruit_hid`. No separate debouncer library is needed.

## 5. Copy the firmware

Copy `firmware/code.py` from this package onto the **root of the CIRCUITPY drive**. Its destination is `CIRCUITPY/code.py`, not `CIRCUITPY/firmware/code.py` or `CIRCUITPY/lib/code.py`.

| Destination on the Pico | Contents |
| --- | --- |
| `CIRCUITPY/code.py` | The supplied firmware script |
| `CIRCUITPY/lib/adafruit_hid/` | The folder copied from the Adafruit bundle |

Saving `code.py` causes CircuitPython to restart the program automatically. Give it a moment to connect to the USB host. A standard CircuitPython installation already includes keyboard HID support; this project does not require a custom `boot.py`.

On Windows, check that the filename is **`code.py`**, not **`code.py.txt`**.

## 6. Test the real buttons

1. Open a blank text document such as Notepad and click in it.
2. Tap the four buttons in order. You should see **`asdf`** with a standard QWERTY keyboard layout.
3. Holding a button in Notepad may repeat its letter because the computer repeats held keys. That is normal; the game ignores keyboard autorepeat for attacks.
4. Open the game, click its page, and use the same buttons.
5. Check **holding F while tapping A**: shielding and attacking should work together.

The Pico behaves as a USB keyboard. The computer runs the game; the Pico supplies the button input. No serial connection or browser device pairing is needed.

## How to play

| Control | Behaviour |
| --- | --- |
| **A — Attack** | Tap for normal attacks. Also starts, resumes, and replays a round. |
| **S — Special** | A stronger attack; wait for its cooldown before using it again. |
| **D — Dodge** | Brief invulnerability; time it near the boss attack rather than pressing too early. |
| **F — Shield** | Hold to reduce incoming damage. Shield energy is limited and regenerates after release. |
| **P** | Pause/resume on a normal keyboard. |
| **R** | Restart on a normal keyboard. |

Watch the boss's warning cue. The boss becomes more aggressive after losing half its health. The goal is to reduce the boss's health to zero before yours reaches zero. Releasing and pressing A again starts another round from the end screen.

Sound starts off. Use the sound toggle if you want the game's generated arcade effects. It has no external audio files.

## Useful adjustments

- In `code.py`, change `BUTTON_MAP` if you later move a wire to a different GPIO.
- `DEBOUNCE_SECONDS = 0.020` accepts a change only after the contact has stayed stable for 20 milliseconds.
- The game's main tuning constants are near the top of its JavaScript. Use those to adjust health, damage, cooldowns, or shield behaviour after playtesting.
- Keep the key mapping the same in both scripts if you change any controls.

## Troubleshooting

| Problem | Check |
| --- | --- |
| No RPI-RP2 or CIRCUITPY drive | Use a USB data cable, try another USB port, and hold BOOTSEL while connecting when installing firmware. |
| `No module named adafruit_hid` | The complete `adafruit_hid` folder belongs inside `CIRCUITPY/lib/`. |
| `Incompatible .mpy file` | Replace the HID library with a bundle compatible with the installed CircuitPython major version. |
| No `board`, `digitalio`, or `usb_hid` module on the computer | This script runs on the Pico under CircuitPython, not desktop Python. |
| Pico still appears only as RPI-RP2 | Install the correct CircuitPython `.uf2`; `code.py` is copied only after CIRCUITPY appears. |
| A button seems permanently held | Check the switch terminal pair and confirm the contact is normally open. |
| Keyboard works in Notepad but game does not react | Click the game page, resume it, release all buttons, and press again. |
| Shield does not stay on indefinitely | Its energy is intentionally limited. Release F to recharge it, then press F again. |
| No sound | Sound is off initially. Turn it on, check the browser/tab volume, and interact with the page. |
| Python exception on the board | Use a CircuitPython serial console to read the error. Check `code.py`, the installed HID library, and any existing custom USB configuration in `boot.py`. |

## Demo preparation for the 11-day build

Get keyboard gameplay and a single physical button working first. Then connect the other three, mount the controls, and test them together. Reserve the final two days for playtesting and a full unplug/reconnect rehearsal on the exact computer and USB cable you will use at the event.

Keep an extracted copy of the game on that computer so the demo works without venue Wi-Fi. A normal keyboard and the on-screen buttons provide a fallback while you finish the enclosure.

## Official references

- [CircuitPython firmware for the Raspberry Pi Pico](https://circuitpython.org/board/raspberry_pi_pico/)
- [Adafruit: installing CircuitPython on the Pico](https://learn.adafruit.com/getting-started-with-raspberry-pi-pico-circuitpython/circuitpython)
- [CircuitPython Library Bundle and version matching](https://circuitpython.org/libraries)
- [Adafruit: installing the HID library on a Pico keypad](https://learn.adafruit.com/pico-four-key-macropad/installing-libraries)
- [Adafruit HID keyboard API](https://docs.circuitpython.org/projects/hid/en/latest/api.html#adafruit_hid.keyboard.Keyboard)
- [Official Raspberry Pi Pico pinout](https://pip-assets.raspberrypi.com/categories/610-raspberry-pi-pico/documents/RP-008309-DS-1-Pico-R3-A4-Pinout.pdf)
