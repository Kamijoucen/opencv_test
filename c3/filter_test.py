from utils.filters import SharpenFilter, FindEdgesFilter, BlurFilter, EmbossFilter, strokeEdges

import cv2

img = cv2.imread("images/statue_small.jpg")


if img is None:
    raise ValueError("Image not found")

dst1 = img.copy()
dst2 = img.copy()
dst3 = img.copy()
dst4 = img.copy()
dst5 = img.copy()

SharpenFilter().apply(img, dst1)
FindEdgesFilter().apply(img, dst2)
BlurFilter().apply(img, dst3)
EmbossFilter().apply(img, dst4)
strokeEdges(img, dst5)

cv2.imshow("Original Image", img)
cv2.imshow("Sharpened Image", dst1)
cv2.imshow("Edges Image", dst2)
cv2.imshow("Blurred Image", dst3)
cv2.imshow("Embossed Image", dst4)
cv2.imshow("Stroke Edges Image", dst5)
cv2.waitKey(0)
cv2.destroyAllWindows()
