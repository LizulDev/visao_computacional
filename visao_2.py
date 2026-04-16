import cv2 
import numpy as np

frutas = cv2.imread('./imagens/frutas.png')
frutas_escura = cv2.imread('./imagens/frutas_escuras.png')

hsvFrutas = cv2.cvtColor(frutas, cv2.COLOR_BGR2HSV)
hsvFrutasEscuras = cv2.cvtColor(frutas_escura, cv2.COLOR_BGR2HSV)

#cv2.imshow('Pagina 1 - Frutas - Matiz', hsvFrutas)

# Truque para nao virar tupla
h_escura, _, _ = cv2.split(hsvFrutasEscuras)

h_origin, _, _ = cv2.split(hsvFrutas)

cv2.imshow('Pagina 2', h_origin)

cv2.imshow('Pagina 3', h_escura)

cv2.waitKey(0)

cv2.destroyAllWindows()