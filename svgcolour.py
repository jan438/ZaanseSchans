from PIL import Image
import numpy as np
import cv2
import re
import io
    
def preProcess(img):
  img = img.resize((200, 200)) 
  width, height = img.size
  img = img.quantize(colors=6, kmeans=4).convert('RGB')
  return img

def calculateLuminance(img):
  n_dom_colors = 6
  dom_colors = sorted(img.getcolors(2 ** 24), reverse=True)[:n_dom_colors]
  luminance = []
  for val in dom_colors:
    v = ((0.2126*val[1][0]) + (0.7152*val[1][1]) + (0.0722*val[1][2]))
    luminance.append((-(v)+255))
    luminance = sorted(luminance)
  return [luminance, dom_colors]
   
def convertToBitmap(img):
  imgArray = np.array(img)
  r,g,b = np.split(imgArray,3,axis=2)
  r=r.reshape(-1)
  g=r.reshape(-1)
  b=r.reshape(-1)
  bitmap = list(map(lambda x: int(0.299*x[0]+0.587*x[1]+0.114*x[2]), zip(r,g,b)))
  bitmap = np.array(bitmap).reshape([imgArray.shape[0], imgArray.shape[1]])
  return bitmap


def extract(bitmap, threshold, color):
  bitmap = np.dot((bitmap > threshold).astype(float), 255)
  data = bitmap
  data[data == 0] = 1
  data[data == 255] = 0
  bmp = potrace.Bitmap(data)
  bmp.trace()
  xml = bmp.to_xml()
  pattern = r'(?<=<path d=").*?(?=")'
  pathList = re.findall(pattern, xml)
  body = f'<g transform="scale(0.05, 0.05)" fill="{color}" stroke="none">'
  for path in pathList:
    body += f'<path d="{path}"/>'
  body += "</g>"
  return body

img = "Photos/De_Zoeker_LCD.jpg"
img = Image.open(io.BytesIO(img))
preProcessedImg = preProcess(img)
bitmap = convertToBitmap(preProcessedImg)
colorDetails = calculateLuminance(preProcessedImg)
luminance = colorDetails[0]
dom_colors = colorDetails[1]
# Use color luminance and color for svg extraction
zero = extract(bitmap, luminance[5], f'rgb{dom_colors[5][1]}')
one = extract(bitmap, luminance[4], f'rgb{dom_colors[4][1]}')
two = extract(bitmap, luminance[3], f'rgb{dom_colors[3][1]}')
three = extract(bitmap, luminance[2], f'rgb{dom_colors[2][1]}')
four = extract(bitmap, luminance[1], f'rgb{dom_colors[1][1]}')
five = extract(bitmap, luminance[0], f'rgb{dom_colors[0][1]}')
paths = zero + one + two + three + four + five
header = f'<svg version="1.0" xmlns="http://www.w3.org/2000/svg" width="300" height="300" viewBox="0 0 100 100" >\n'
footer = f'</svg>'
combinedSVG = header + paths + footer
key = input("Wait")
  

  
  
  

