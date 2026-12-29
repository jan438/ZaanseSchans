import os
import sys
import csv
import math
import unicodedata
from pathlib import Path
from datetime import datetime, date, timedelta
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.lib.units import inch, mm
from svglib.svglib import svg2rlg, load_svg_file, SvgRenderer
from reportlab.graphics import renderPDF

zaanseschansfont = "LiberationSerif"
pointszs = (52.47904, 4.81223, 52.47102, 4.82441)
w_hzs = (824, 890)
xzs = 25
yzs = 100
scale = 0.65
geodata = []
A4_height = A4[1]
A4_width = A4[0]
width = A4_width
height = A4_height
left_padding = 0
bottom_padding = 0
outsidearea = "#ffff7f"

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
    if lat < points[0] and lat > points[2] and lon > points[1] and lon < points[3]:
        (x, y) = scale_to_img((lat, lon), points, w_h, factor)
    renderPDF.draw(scaleSVG("SVG/" + name + ".svg", 0.1), my_canvas, xzs + x - 3, yzs + y)
    c.setFont(zaanseschansfont, 5)
    c.setFillColor(HexColor("#000000"))
    c.drawString(bx + x, by + y - 3, displayname)
       
if sys.platform[0] == 'l':
    path = "/home/jan/git/ZaanseSchans"
if sys.platform[0] == 'w':
    path = "C:/Users/janbo/OneDrive/Documents/GitHub/ZaanseSchans"
os.chdir(path)
pdfmetrics.registerFont(TTFont('LiberationSerif', 'LiberationSerif-Regular.ttf'))
file_to_open = "Data/geo.csv"    
with open(file_to_open, 'r') as file:
    csvreader = csv.reader(file, delimiter = ';')
    countgeo = 0
    for row in csvreader:
        geodata.append(row)
        countgeo += 1
my_canvas = canvas.Canvas("PDF/ZaanseSchans.pdf")
my_canvas.setTitle("Zaanse Schans")
my_canvas.setFillColor(HexColor(outsidearea))
my_canvas.rect(left_padding, bottom_padding, width, height, fill=1)
my_canvas.drawImage("PDF/map.png", xzs, yzs, w_hzs[0] * scale, w_hzs[1] * scale)
for i in range(countgeo):
   markplace(my_canvas, xzs, yzs, float(geodata[i][1]), float(geodata[i][2]), pointszs, w_hzs, '#00aaff', scale, geodata[i][0], 3.0, geodata[i][5], geodata[i][6])
my_canvas.save()
key = input("Wait")
