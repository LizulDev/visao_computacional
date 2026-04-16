import cv2
import numpy as np
import random
from matplotlib import pyplot as plt

'''Segmentacao de imagens '''

'''
    plt.hist(imgO.ravel(), 256, color='gray')

    plt.axvline(x=ret, color='r', label=f'Limiar {ret}')
    plt.title("histogram")
    plt.legend()    
'''


'''Linearizacao
    - Thresholding ou binarizaçao

    Metodo de OTSU
    
    Binarização adaptativa

    - Binarizacao com mascara para um segmento especifico

    Segmentacao por cor
    - HSV 0 - 179

    verdeRGB = np.uint([[[0, 255,0]]])
    verdeHSV = 

    '''
def main():

    imgO = cv2.imread(f"./imagens/{"CHAPLIN2".lower()}.jpg")

    img_HSV = cv2.cvtColor(imgO, cv2.COLOR_BGR2HSV)

    tomClaro = np.array([160, 100, 100])
    tomEscuro = np.array([200, 255, 255])

    imgSegmentada = cv2.inRange(img_HSV, tomClaro, tomEscuro)

    #Linearizalçao - Separar um uma imagem com binarizacao

    #metedo = cv2.THRESH_BINARY
    #metodo = cv2.THRESH_TOZERO
    #metodo = cv2.THRESH_TOZERO_INV
    #metodo = cv2.THRESH_BINARY + cv2.THRESH_OTSU

    #ret, imgBin = cv2.threshold(imgO, 0, 255, metodo)

    #img_adaptativa = cv2.adaptiveThreshold(imgO, 
    #                                       255, 
    #                                       cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
    #                                       cv2.THRESH_BINARY_INV, 31, 5)

    cv2.imshow("Imagem original ", imgO)
    cv2.imshow("Imagem binarizada adaptativa", imgSegmentada)

    cv2.waitKey(0)

    cv2.destroyAllWindows()

    return

if __name__ == "__main__":
    main()