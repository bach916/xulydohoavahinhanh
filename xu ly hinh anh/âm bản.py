import cv2
img = cv2.imread("h1.jpg")
negative = 255 - img
cv2.imshow("1", img)
cv2.imshow("2", negative)
cv2.waitKey(0)
cv2.destroyAllWindows()
cv2.imwrite("negative_h1.jpg", negative)
