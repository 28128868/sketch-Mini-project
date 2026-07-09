import cv2

# Read image
image = cv2.imread("photo.jpg")

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Invert image
invert = 255 - gray

# Blur image
blur = cv2.GaussianBlur(invert, (21, 21), 0)

# Invert blurred image
invert_blur = 255 - blur

# Create sketch
sketch = cv2.divide(gray, invert_blur, scale=256.0)

# Show images
cv2.imshow("Original", image)
cv2.imshow("Sketch", sketch)

# Save sketch
cv2.imwrite("sketch.jpg", sketch)

cv2.waitKey(0)
cv2.destroyAllWindows()