# --------------------------------------------------------------
# Import necessary libraries for:
# 1. Image processing (OpenCV)
# 2. Numerical operations (NumPy)
# 3. Displaying images (Matplotlib)
import cv2
import numpy as np
import matplotlib.pyplot as plt
# --------------------------------------------------------------

# --------------------------------------------------------------
# Define a utility function to display images using Matplotlib.
def display_image(title, image):
    """Utility function to display an image."""
    plt.figure(figsize=(8, 8))

    if len(image.shape) == 2:  # Grayscale image
        plt.imshow(image, cmap="gray")
    else:  # Color image
        plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))

    plt.title(title)
    plt.axis("off")
    plt.show()
# --------------------------------------------------------------

# --------------------------------------------------------------
# Define the main interactive function for edge detection.
def interactive_edge_detection(image_path):
    """Interactive activity for edge detection and filtering."""
    image = cv2.imread(image_path)
    if image is None:
        print("Error: Image not found!")
        return
    
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    display_image("Original Grayscale Image", gray_image)

    print("\nSelect an option:")
    print("1) Sobel Edge Detection")
    print("2) Canny Edge Detection")
    print("3) Laplacian Edge Detection")
    print("4) Gaussian Smoothing")
    print("5) Median Filtering")
    print("6) Exit") 

    while True:
        choice = input("Enter your choice: ").strip()
        
        if choice == "1":
            # Sobel Edge Detection
            sobelx = cv2.Sobel(gray_image, cv2.CV_64F, 1, 0, ksize=3)
            sobely = cv2.Sobel(gray_image, cv2.CV_64F, 0, 1, ksize=3)
            combined_sobel = cv2.bitwise_or(cv2.convertScaleAbs(sobelx), cv2.convertScaleAbs(sobely))

            display_image("Sobel Edge Detection", combined_sobel)

        elif choice == "2":
            # Canny Edge Detection
            try:
                lower_threshold = int(input("Enter lower threshold (default: 100): ") or 100)
                upper_threshold = int(input("Enter upper threshold (default: 200): ") or 200)
                edges = cv2.Canny(gray_image, lower_threshold, upper_threshold)
                display_image("Canny Edge Detection", edges)
            except ValueError:
                print("Invalid input! Please enter numeric values.")

        elif choice == "3":
            # Laplacian Edge Detection
            laplacian = cv2.Laplacian(gray_image, cv2.CV_64F)
            laplacian_abs = cv2.convertScaleAbs(laplacian)
            display_image("Laplacian Edge Detection", laplacian_abs)

        elif choice == "4":
            # Gaussian Smoothing
            try:
                kernel_size = int(input("Enter kernel size (odd number, default: 5): ") or 5)
                if kernel_size % 2 == 0:
                    print("Kernel size must be an odd number!")
                    continue
                blur = cv2.GaussianBlur(image, (kernel_size, kernel_size), 0)
                display_image("Gaussian Smoothing", blur)
            except ValueError:
                print("Invalid input! Please enter an odd number.")

        elif choice == "5":
            # Median Filtering
            try:
                kernel_size = int(input("Enter kernel size (odd number, default: 5): ") or 5)
                if kernel_size % 2 == 0:
                    print("Kernel size must be an odd number!")
                    continue
                median_filtered = cv2.medianBlur(image, kernel_size)
                display_image("Median Filtered Image", median_filtered)
            except ValueError:
                print("Invalid input! Please enter an odd number.")

        elif choice == "6":
            print("Exiting the program...")
            break
        
        else:
            print("Invalid choice! Try again.")
# --------------------------------------------------------------

# Provide the image path from the local directory
image_path = r"C:\Users\ADMIN\Documents\Codes\AI EXPERT prime\Module 2\lesson 4\lilo.jpeg"
interactive_edge_detection(image_path)
