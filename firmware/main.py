import board
import time
import neopixel
from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.modules import Module
from kmk.modules.layers import Layers
from kmk.modules.encoder import EncoderHandler
from kmk.extensions.media_keys import MediaKeys
from kmk.scanners.keypad import KeysScanner

# -- Settings--
encoder_reversed = False

encoder_divisor = 4

# LEDs (SK6812)
led_num = 6

# Layer Colors:
layer0 = (29, 45, 68)
layer1 = (62, 92, 118)
layer2 = (115, 140, 171)
layer3 = (255, 255, 255)
layer4 = (255, 255, 255)

status_led = 5
status_color = (0, 255, 0)
status_duration = 0.25
status_off_time = 0 # 0 = Off

pixels = neopixel.NeoPixel(board.D6, led_num, brightness=0.1, auto_write = True) # brightness=0.1

# Turn off all Leds on boot
pixels.fill((0, 0, 0))

# Keyboard Setup
keyboard = KMKKeyboard()
keyboard.modules.append(Layers())
keyboard.extensions.append(MediaKeys())

#Indivdual GPIO for each key:
keyboard.matrix = KeysScanner(pins=(board.D0, board.D1, board.D2, board.D3), value_when_pressed=False, pull=True) # Each COLOMN individual gpio

# Encoder Setup
encoder_handler = EncoderHandler()
keyboard.modules.append(encoder_handler)

encoder_handler.pins = (
    (board.D10, board.D9, board.D8, encoder_reversed, encoder_divisor),
)

encoder_handler.map = [
    # Layer 0
    [(KC.TO(1), KC.NO, KC.P)],  # REPLACE THE PUSH

    # Layer 1
    [(KC.TO(2), KC.TO(0), KC.P)],

    # Layer 2
    [(KC.TO(3), KC.TO(1), KC.P)],

    # Layer 3 (extra space for expansion)
    [(KC.TO(4), KC.TO(2), KC.P)],

    # Layer 4
    [(KC.NO, KC.TO(3), KC.P)],
]


# Keymap
keyboard.keymap = [
    #layer 0
    [KC.LCTL(KC.C), KC.LCTL(KC.V), KC.LCTL(KC.Z), KC.LCTL(KC.Y)], #Copy, paste, undo, redo

    #layer 1 - (I already have a stero sound system so no need for volume wheel)
    [KC.LCTL(KC.F), KC.RWIN(KC.V), KC.RWIN(KC.E), KC.RWIN(KC.LSFT(KC.S))], #CTRL + F, clipboard, File explorer, Screenshots

    #layer 2
    [KC.MEDIA_PLAY_PAUSE, KC.LCTL(KC.LSFT(KC.M)), KC.LCTL(KC.LSFT(KC.B)), KC.MUTE], # Pause unpause, mute discord mic, defen discord, mute pc

    #ETC - MORE WHEN I FEEL LIKE IT :D

    #layer 3
    [KC.NO, KC.NO, KC.NO, KC.NO],

    #layer 4
    [KC.NO, KC.NO, KC.NO, KC.NO],
]


# Menu!

# Check what layer we are on:
def what_layer(keyboard):
    if not keyboard.active_layers:
        return 0
    return keyboard.active_layers[-1]

# Turn the layer led on and change the colors:
def layer_led(layer):
    pixels.fill((0, 0, 0))

    if layer == 0:
        pixels[0] = layer0
    
    elif layer == 1:
        pixels[0] = layer1
        pixels[1] = layer1

    elif layer == 2:
        pixels[0] = layer2
        pixels[1] = layer2
        pixels[2] = layer2
    
    elif layer == 3:
        pixels[0] = layer3
        pixels[1] = layer3
        pixels[2] = layer3
        pixels[3] = layer3
    
    else:
        pixels[0] = layer4
        pixels[1] = layer4
        pixels[2] = layer4
        pixels[3] = layer4
        pixels[4] = layer4
    # Keep status on
    if status_off_time:
        pixels[status_led] = status_color

# Show status led when button press
def show_status():
    global status_off_time
    status_off_time = time.monotonic() + status_duration
    pixels[status_led] = status_color


# Checks for changes
class LayerWatcher(Module):
    def __init__(self):
        self.last_layer = -1

    # Change layer
    def update(self, keyboard):
        global status_off_time

        layer = what_layer(keyboard)
        if layer != self.last_layer:
            self.last_layer = layer
            layer_led(layer)

        if status_off_time and time.monotonic() >= status_off_time:
            status_off_time = 0
            pixels[status_led] = (0, 0, 0)

    # Find keys
    def during_bootup(self, keyboard):
        self.update(keyboard)

    def before_matrix_scan(self, keyboard):
        self.update(keyboard)

    def after_matrix_scan(self, keyboard):
        pass
    # Turn on status id after key
    def before_hid_send(self, keyboard):
        pass
    def after_hid_send(self, keyboard):
        if keyboard.keys_pressed:
            show_status()

    def on_powersave_enable(self, keyboard):
        pass
    def on_powersave_disable(self, keyboard):
        pass

keyboard.modules.append(LayerWatcher())

if __name__ == "__main__":
    keyboard.go()