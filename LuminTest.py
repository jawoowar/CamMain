from picamera2 import Picamera2
import numpy as np
import time

picam2 = Picamera2()
config = picam2.create_preview_configuration(
    main={"size": (640, 480), "format": "YUV420"}
)
picam2.configure(config)
picam2.start()
time.sleep(1)  # let auto exposure settle

try:
    while True:
        yuv = picam2.capture_array("main")   # shape: (h * 3/2, w)
        h = 480
        y_plane = yuv[:h, :]                 # top h rows = Y (luma)
        mean_luma = float(np.mean(y_plane))  # 0-255
        print(f"Mean luminance: {mean_luma:.1f} / 255")
        time.sleep(0.5)
finally:
    picam2.stop()