from picamera2 import Picamera2, Preview
import time

from gpiozero import Button
from signal import pause


key1 = Button(23, pull_up=True, bounce_time=0.05)

picam2 = Picamera2()

def CamCreate():
	config = picam2.create_preview_configuration(raw={'format': 'SBGGR10_CSI2P', 'size': (1332, 990)})

	picam2.title_fields = ["ExposureTime", "AnalogueGain"]
	#picam2.configure(config)

	picam2.preview_configuration.main.size = (320, 240)

	picam2.configure('preview')

	picam2.start_preview(Preview.QT)

	picam2.start()

def TakeImage():

	time.sleep(2)

	picam2.capture_file("test.jpg")

	time.sleep(2)

	picam2.stop_preview()

def ExposureChange():


def KeyPressed():
	print("key pressed")
	TakeImage()


if __name__ == "__main__":
	CamCreate()
	while True:
		key1.when_pressed = lambda: KeyPressed()
