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

pointszs = (52.48111, 4.81218, 52.47026, 4.82439)
w_hzs = (1932, 1973)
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
def scale_to_img(lat_lon, points, w_h, factor):
    old = (points[2], points[0])
    new = (0, w_h[1])
    y = ((lat_lon[0] - old[0]) * (new[1] - new[0]) / (old[1] - old[0]))
    old = (points[1], points[3])
    new = (0, w_h[0])
    x = ((lat_lon[1] - old[0]) * (new[1] - new[0]) / (old[1] - old[0]))
    return int(x) * factor, int(y * factor)
def markplace(c, bx, by, lat, lon, points, w_h, color, factor, name, radius, lnk, displayname):
    c.setFillColor(HexColor(color))
    x = 0
    y = 0
    print(bx, by, lat, lon, points)
    if lat < points[0] and lat > points[2] and lon > points[1] and lon < points[3]:
        (x, y) = scale_to_img((lat, lon), points, w_h, factor)
    c.circle(bx + x, by + y, radius, stroke=0, fill=1)    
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
my_canvas.drawImage("PDF/map.png", xzs, yzs, w_hzs[0] * scale, w_hzs[1] * scale)
markplace(my_canvas, xzs, yzs, float(geodata[0][1]), float(geodata[0][2]), pointszs, w_hzs, '#00aaff', scale, geodata[0][0], 3.0, geodata[0][5], geodata[0][6])
markplace(my_canvas, xzs, yzs, float(geodata[1][1]), float(geodata[1][2]), pointszs, w_hzs, '#00aaff', scale, geodata[1][0], 3.0, geodata[1][5], geodata[1][6])
renderPDF.draw(scaleSVG("SVG/DeZoeker.svg", 0.25), my_canvas, xzs + 188, yzs + 199)
my_canvas.save()
key = input("Wait")
