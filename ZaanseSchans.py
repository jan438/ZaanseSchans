import os
import sys
import csv
import math
import unicodedata
from pathlib import Path
from datetime import datetime, date, timedelta
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.units import inch, mm
from svglib.svglib import svg2rlg, load_svg_file, SvgRenderer
from reportlab.graphics import renderPDF

pointsz = (52.48111, 4.81218, 52.47026, 4.82439)
w_ha = (1932, 1973)
xzs = 100
yzs = 100
scale = 0.2
geodata = []

def scaleSVG(svgfile, scaling_factor):
    svg_root = load_svg_file(svgfile)
    svgRenderer = SvgRenderer(svgfile)
    drawing = svgRenderer.render(svg_root)
    scaling_x = scaling_factor
    scaling_y = scaling_factor
    drawing.width = drawing.minWidth() * scaling_x
    drawing.height = drawing.height * scaling_y
    drawing.scale(scaling_x, scaling_y)
    return drawing
    
file_to_open = "Data/geo.csv"    
with open(file_to_open, 'r') as file:
    csvreader = csv.reader(file, delimiter = ';')
    count = 0
    for row in csvreader:
        geodata.append(row)
        count += 1
        
if sys.platform[0] == 'l':
    path = "/home/jan/git/ZaanseSchans"
if sys.platform[0] == 'w':
    path = "C:/Users/janbo/OneDrive/Documents/GitHub/ZaanseSchans"
os.chdir(path)
my_canvas = canvas.Canvas("PDF/ZaanseSchans.pdf")
my_canvas.drawImage("PDF/map.png", xzs, yzs, w_ha[0] * scale, w_ha[1] * scale)
renderPDF.draw(scaleSVG("SVG/DeZoeker.svg", 0.25), my_canvas, xzs + 188, yzs + 199)
my_canvas.save()
key = input("Wait")
