import numpy
import cv2

img = numpy.zeros((3, 3), dtype=numpy.uint8)

print(img)

# 将黑色灰度图像转换为彩色图像（蓝，绿，红）
img = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)

print(img)