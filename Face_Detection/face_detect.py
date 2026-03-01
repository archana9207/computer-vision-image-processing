import cv2

# Load the cascade
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

# Read the input image
# NOTE: Replace the path below with the actual image path
img = cv2.imread(r"C:\Users\pmach\Downloads\250.jpg")

# Check if image is loaded properly
if img is None:
    print("Error: Image not found or path is incorrect")
    exit()

# Convert into grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Detect faces
# The function returns a list of rectangles (x, y, w, h)
faces = face_cascade.detectMultiScale(
    gray,
    scaleFactor=1.1,
    minNeighbors=4
)

# Draw rectangle around the faces
for (x, y, w, h) in faces:
    # Arguments: image, top-left corner, bottom-right corner, color (BGR), thickness
    cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 0), 2)

# Display the output
cv2.imshow('img', img)
cv2.waitKey(0)
cv2.destroyAllWindows()
