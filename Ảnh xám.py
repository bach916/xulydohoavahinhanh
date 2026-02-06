import cv2

img_color = cv2.imread("h1.jpg")

if img_color is None:
    print("Không đọc được ảnh")
    exit()

img_gray = cv2.cvtColor(img_color, cv2.COLOR_BGR2GRAY)

cv2.imshow("Anh mau", img_color)
cv2.imshow("Anh xam", img_gray)

cv2.waitKey(0)
cv2.destroyAllWindows()
