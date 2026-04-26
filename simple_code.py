import cv2

img = cv2.imread('image.jpg')

if img is None:
    print("Error: Image not found")
else:
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    bright = cv2.convertScaleAbs(img, alpha=1, beta=50)

    contrast = cv2.convertScaleAbs(img, alpha=1.5, beta=0)

    cv2.imwrite('gray.jpg', gray)
    cv2.imwrite('bright.jpg', bright)
    cv2.imwrite('contrast.jpg', contrast)

    print("Processing Done")