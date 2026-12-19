from picamera2 import Picamera2, Preview
import time

from gpiozero import Button
from signal import pause

import numpy as np

import math


Exposure = 10000
iso = 1.0
Apature = 2.0

ExposureClampLower = 1000
ExposureClampUpper = 1000000

isoClampLower = 1.0
isoClampUpper = 64.0

AperatureClampLower = 1.0
AperatureClampUpper = 16.0

stopType = 2



key1 = Button(23, pull_up=True, bounce_time=0.05)
key2 = Button(24, pull_up=True, bounce_time=0.05)
key3 = Button(25, pull_up=True, bounce_time=0.05)

picam2 = Picamera2()

def CamCreate():
	config = picam2.create_preview_configuration(main={'size': (640, 480), 'format': 'RGB888'})

	picam2.title_fields = ["ExposureTime", "AnalogueGain"]
	#picam2.configure(config)

	picam2.preview_configuration.main.size = (320, 240)

	picam2.configure('preview')

	picam2.set_controls({"AeEnable": False, "AnalogueGain": iso, "ExposureTime": Exposure})

	picam2.start_preview(Preview.QT)

	picam2.start()

def TakeImage():

	time.sleep(2)

	picam2.capture_file("test.jpg")

	time.sleep(2)

	picam2.stop_preview()

def ExposureChange():
	global Exposure
	Exposure += 1000
	picam2.set_controls({"ExposureTime": Exposure})
	print(Exposure)

def IsoChange():
	global iso
	iso += 1.0
	picam2.set_controls({"AnalogueGain": iso})
	print(iso)

def KeyPressed():
	print(picam2.capture_metadata()['Lux'])

def Luminance():
	frame = picam2.capture_array()
	b, g, r = frame[..., 0], frame[..., 1], frame[..., 2]
	luma = 0.299 * r + 0.587 * g + 0.114 * b
	print(luma.mean())

def Auto():
	frame = picam2.capture_array()
	b, g, r = frame[..., 0], frame[..., 1], frame[..., 2]
	luma = 0.299 * r + 0.587 * g + 0.114 * b
	lumaMean = luma.mean()

	while lumaMean < 127:
		global Exposure
		global iso

		bestDistance = 127
		bestLuma = 0
		bestExposure = 0
		bestIso = 0

		if (Exposure < ExposureClampUpper) and (luma.mean() < 127):
			Exposure *= stopType
		picam2.set_controls({"ExposureTime": Exposure})
		print("exposure: ", Exposure)
		frame = picam2.capture_array()
		b, g, r = frame[..., 0], frame[..., 1], frame[..., 2]
		luma = 0.299 * r + 0.587 * g + 0.114 * b
		lumaMean = luma.mean()
		print("luminance: ", lumaMean)

		currentDistance = math.dist(math.trunc(lumaMean), 127)
		if currentDistance < bestDistance:
			bestDistance = currentDistance
			bestLuma = lumaMean
			bestExposure = Exposure
			bestIso = iso
		else:
			Exposure = bestExposure
			iso = bestIso
			picam2.set_controls({"ExposureTime": Exposure, "AnalogueGain": iso})
			print("best exposure: ", Exposure)
			print("best iso: ", iso)
			print("best luminance: ", bestLuma)
			break

"""
		if (iso < isoClampUpper) and (lumaMean < 127):
			iso *= stopType
		picam2.set_controls({"AnalogueGain": iso})
		print("iso: ", iso)
		frame = picam2.capture_array()
		b, g, r = frame[..., 0], frame[..., 1], frame[..., 2]
		luma = 0.299 * r + 0.587 * g + 0.114 * b
		lumaMean = luma.mean()
		print("luminance: ", lumaMean)

		currentDistance = math.dist(lumaMean, 127)
		if currentDistance < bestDistance:
			bestDistance = currentDistance
			bestLuma = lumaMean
			bestExposure = Exposure
			bestIso = iso
		else:
			Exposure = bestExposure
			iso = bestIso
			picam2.set_controls({"ExposureTime": Exposure, "AnalogueGain": iso})
			print("best exposure: ", Exposure)
			print("best iso: ", iso)
			print("best luminance: ", bestLuma)
			break
"""

"""
	if lumaMean > 127:
		while lumaMean > 127:
			if (Exposure > ExposureClampLower) and (lumaMean > 127):
				Exposure = round(Exposure / stopType)
			picam2.set_controls({"ExposureTime": Exposure})
			print("exposure: ", Exposure)
			frame = picam2.capture_array()
			b, g, r = frame[..., 0], frame[..., 1], frame[..., 2]
			luma = 0.299 * r + 0.587 * g + 0.114 * b
			lumaMean = luma.mean()
			print("luminance: ", lumaMean)

			if (iso > isoClampLower) and (lumaMean > 127):
				iso = round(iso / stopType)
			picam2.set_controls({"AnalogueGain": iso})
			print("iso: ", iso)
			frame = picam2.capture_array()
			b, g, r = frame[..., 0], frame[..., 1], frame[..., 2]
			luma = 0.299 * r + 0.587 * g + 0.114 * b
			lumaMean = luma.mean()
			print("luminance: ", lumaMean)
"""

if __name__ == "__main__":
	CamCreate()
	while True:
		key1.when_pressed = lambda: Auto()
		key2.when_pressed = lambda: ExposureChange()
		key3.when_pressed = lambda: IsoChange()
