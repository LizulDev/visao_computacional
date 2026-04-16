import cv2
import numpy as np

img = cv2.imread("./imagens/Cosmos.jpg")

elemento_estrut = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))

#pt 1

'''
img_processada = cv2.morphologyEx(img, cv2.MORPH_GRADIENT, elemento_estrut)

cv2.imshow("imagem processada", img_processada)

cv2.imshow("Imagem original", img)
'''

# pt2 TOPHAT
'''
img_processada = cv2.morphologyEx(img, cv2.MORPH_TOPHAT, elemento_estrut)

cv2.imshow("Imagem original", img)

cv2.imshow("imagem processada", img_processada)
'''

#pt3 


cv2.waitKey(0)

cv2.destroyAllWindows()
