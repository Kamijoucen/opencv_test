from pathlib import Path

import cv2
import numpy as np
from scipy import ndimage

kernel_3x3 = np.array([[-1, -1, -1],
                       [-1,  20, -1],
                       [-1, -1, -1]])

kernel_5x5 = np.array([[-1, -1, -1, -1, -1],
                       [-1,  1,  2,  1, -1],
                       [-1,  2,  4,  2, -1],
                       [-1,  1,  2,  1, -1],
                       [-1, -1, -1, -1, -1]])

img = cv2.imread("images/statue_small.jpg", 0)

if img is None:
    raise FileNotFoundError("Unable to read image")


k3 = ndimage.convolve(img, kernel_3x3)
k5 = ndimage.convolve(img, kernel_5x5)

blurred = cv2.GaussianBlur(img, (17, 17), 0)

g_hpf = img - blurred

cv2.imshow("3x3 HPF", k3)
cv2.imshow("5x5 HPF", k5)
cv2.imshow("Gaussian HPF", blurred)
cv2.imshow("g_hpf", g_hpf)
cv2.waitKey(0)
cv2.destroyAllWindows()