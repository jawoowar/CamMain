from gpiozero import Button
from signal import pause

from picamera2 import Picamera2, Preview
import time

import test

key1 = Button(23, pull_up=True, bounce_time=0.05)
key2 = Button(24, pull_up=True, bounce_time=0.05)
key3 = Button(25, pull_up=True, bounce_time=0.05)

def key_pressed():
	print("key pressed")

while True:
	key1.when_pressed = test.startCam()
	key2.when_pressed = key_pressed
	key3.when_pressed = key_pressed
