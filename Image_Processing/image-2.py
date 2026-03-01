import cv2
import numpy as np

def load_convert_and_save_image(input_file_path, output_file_path):
    """
    Loads a color image, converts it to grayscale,
    displays both, and saves the grayscale image.
    """

    print("--- 2. Load, Convert, Display, and Save ---")

    # Load color image
    color_image = cv2.imread(input_file_path)

    if color_image is None:
        print(f"Error: Could not load image from '{input_file_path}'. Check file path.")
        return

    # Original image dimensions
    height, width, channels = color_image.shape
    print(f"Original Image: {width}x{height} with {channels} channels (Color)")

    # Convert to grayscale
    grayscale_image = cv2.cvtColor(color_image, cv2.COLOR_BGR2GRAY)

    # Display images
    cv2.imshow("1. Color Image (Original)", color_image)
    cv2.imshow("2. Grayscale Image (Converted)", grayscale_image)

    # Wait for key press
    cv2.waitKey(0)

    # Save grayscale image
    success = cv2.imwrite(output_file_path, grayscale_image)

    if success:
        print(f"Grayscale image successfully saved to '{output_file_path}'.")
        h_gray, w_gray = grayscale_image.shape
        print(f"Saved Image: {w_gray}x{h_gray} with 1 channel (Grayscale)")
    else:
        print("Error: Could not save the image.")

    cv2.destroyAllWindows()


if __name__ == "__main__":
    load_convert_and_save_image(r"C:\Users\pmach\Downloads\images.jpg", "grayscale_output.jpg")
