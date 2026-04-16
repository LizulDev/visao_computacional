import cv2
import numpy as np

#imagem = cv2.imread('./imagens/cores.png')

#b, r, g = cv2.split()

frutas = cv2.imread('./imagens/frutas.png')

# Diminuir luminosidade da imagem 
frutas_escuras = cv2.subtract(frutas, (50, 50, 50, 0))

# Salva no formato desejado
cv2.imwrite('./imagens/frutas_escuras.png', frutas_escuras)

cv2.imshow('Frutas Original', frutas)

cv2.imshow('Frutas Escuras', frutas_escuras)

cv2.waitKey(0)

cv2.destroyAllWindows()