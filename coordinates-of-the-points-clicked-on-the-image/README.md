
# Coordinates of Points Clicked on Image (OpenCV Project)

## 📖 Introduction
This project is a simple interactive tool built using **Python and OpenCV** that allows you to click on an image and get:
- The **coordinates** of the clicked point.
- The **RGB color values** of the clicked pixel.
- Visual feedback by marking the clicked point with circles and text annotations.

It’s a handy project for learning computer vision basics, understanding image pixel values, and working with mouse events in OpenCV.

---

## ✨ Features
- 📍 **Left Click** → Display the (x, y) coordinates of the clicked point in **dark brown** text with a **red dot**.
- 🎨 **Right Click** → Display the RGB color values at the clicked pixel in **yellow** text with a **blackish white dot**.
- 🔄 **Middle Click** → Reset the image to its original state (remove all annotations).
- 🛡️ Error handling if the image file cannot be found or loaded.

---

## 🚀 How to Run in VS Code
1. **Clone / Download** this repository to your system.  
2. Place an image (e.g., `volleyball.jpg`) in the same folder as the script.  
3. Open the project in **Visual Studio Code**.  
4. Install required dependencies (if not already installed):
   ```bash
   pip install opencv-python
````

5. Run the script:

   ```bash
   python coordinates.py
   ```
6. A window will open with the image.

   * Left Click → Shows coordinates.
   * Right Click → Shows RGB values.
   * Middle Click → Resets the image.

---
* **LinkedIn**: [pavankumar022](https://www.linkedin.com/in/pavankumar022)
* **Email**: [pawankumar73380@gmail.com](mailto:pawankumar73380@gmail.com)
