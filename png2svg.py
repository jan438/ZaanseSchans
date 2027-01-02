import os
import sys
import cv2
import subprocess
import numpy as np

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
