import cv2

img = cv2.imread('./imagens/unoesc.png')

cv2.imwrite('./imagens/lossless.bmp', img)
cv2.imwrite('./imagens/lossless.jpg', img) # imagem serrilhada após compressão

