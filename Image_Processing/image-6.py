import cv2
import numpy as np

def apply_gaussian_blur(file_path):
    """Applies a Gaussian Blur filter to smooth the image."""

    print("--- 7. Applying Gaussian Blur Filter ---")

    image = cv2.imread(file_path)

    if image is None:
        print("Error loading image.")
        return

    # Kernel size must be odd numbers
    kernel_size = (15, 15)

    blurred_image = cv2.GaussianBlur(image, kernel_size, 0)

    print(f"Applied Gaussian Blur with Kernel Size: {kernel_size}")

    cv2.imshow("1. Original Image", image)
    cv2.imshow("2. Blurred Image (Gaussian)", blurred_image)

    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    apply_gaussian_blur(r"C:\Users\pmach\Downloads\images.jpg")
