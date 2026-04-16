import cv2
import numpy as np
import random

img = cv2.imread("./imagens/motor.png", 0)
cinza = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
bordas = cv2.Canny(img, 95, 150)

contornos, _ = cv2.findContours(bordas, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

#img_contornos_isolados = np.zeros_like(img)

print(f"numero de contornos: {len(contornos)}")

for i, c in enumerate(contornos):
    if cv2.coutourArea(c)> 50:

        hull = cv2.convexHull(c)

        cor = (random.randint(0, 255),random.randint(0, 255),random.randint(0, 255))
        cv2.drawContours(img, [hull], -1, cor, 2)
    
    

''' SOBEL
imagem_cinza = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

sobelx = cv2.Sobel(imagem_cinza, cv2.CV_8U, 1, 0, ksize=3)
'''

#Laplaciano
'''
img_filtrada = cv2.Laplacian(img, cv2.CV_8U)

img_realcada = cv2.subtract(img, img_filtrada)
'''
'''
cv2.imshow("filtrada", img_filtrada)
cv2.imshow("Imagem realçada", img_realcada)'''

cv2.imshow("original", img)


cv2.imshow("bordas", bordas)

cv2.imshow("Cortornos Isolados", contornos)




'''
cv2.imshow("Cinza", imagem_cinza)
cv2.imshow("Sobelx", sobelx)
'''

cv2.waitKey()

cv2.destroyAllWindows()