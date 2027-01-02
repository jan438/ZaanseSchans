import os
import sys
import cv2
import subprocess
import numpy as np

# Loading our images
# Background/Input image
#background = cv2.imread('Assets/img1.jpg')  
# Overlay image
#overlay_image = cv2.imread('Assets/overlay3.png')  
# Resize the overlay image to match the bg image dimensions
#overlay_image = cv2.resize(overlay_image, (1000, 1000))
#h, w = overlay_image.shape[:2]
# Create a new np array
#shapes = np.zeros_like(background, np.uint8)
# Put the overlay at the bottom-right corner
#shapes[background.shape[0]-h:, background.shape[1]-w:] = overlay_image
# Change this into bool to use it as mask
#mask = shapes.astype(bool)
# We'll create a loop to change the alpha
# value i.e transparency of the overlay
#for alpha in np.arange(0, 1.1, 0.1)[::-1]:
    # Create a copy of the image to work with
    #bg_img = background.copy()
    # Create the overlay
    #bg_img[mask] = cv2.addWeighted(bg_img, 1 - alpha, shapes, alpha, 0)[mask]
    # print the alpha value on the image
    #cv2.putText(bg_img, f'Alpha: {round(alpha,1)}', (50, 200),
    #cv2.FONT_HERSHEY_PLAIN, 8, (200, 200, 200), 7)

if sys.platform[0] == 'l':
    path = "/home/jan/git/ZaanseSchans/Photos"
if sys.platform[0] == 'w':
    path = "C:/Users/janbo/OneDrive/Documents/GitHub/ZaanseSchans/Photos"
os.chdir(path)
potrace_path = r"potrace"
input_extensions = (".png")
output_folder = "SVG"
os.makedirs(output_folder, exist_ok=True)
for file in os.listdir("."):
    if file.lower().endswith(input_extensions):
        name = os.path.splitext(file)[0]
        img = cv2.imread(file, cv2.IMREAD_GRAYSCALE)
        _, bw = cv2.threshold(img, 150, 200, cv2.THRESH_BINARY)
        pbm_file = f"{name}.pbm"
        cv2.imwrite(pbm_file, bw)
        svg_path = os.path.join(output_folder, f"{name}.svg")
        subprocess.run([
            potrace_path,
            pbm_file,
            "-s",
            "-o",
            svg_path
        ], check=True)
        os.remove(pbm_file)
        print(f"Vector SVG created: {svg_path}")
key = input("Wait")
