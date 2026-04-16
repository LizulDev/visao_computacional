import cv2
import numpy as np

'''
    Remova a marca d'água da imagem assinatura.png utilizando segmentação de imagens. <- 1



'''


def main():

    img = cv2.imread("./imagens/assinatura.png", 0) #[].jpg [].jpeg [].png 

    if img is None:
        print("imagem não encontrada!")
    
    metodo = cv2.THRESH_BINARY + cv2.THRESH_OTSU
    #1

    ret, imgBin = cv2.threshold(img, 128, 255, metodo)

    
    imgBlur = cv2.GaussianBlur(imgBin, (5, 5), 0)

    cv2.imshow("IMagem 1", img)
    cv2.imshow("IMagem binarizada", imgBlur)

    
    cv2.waitKey(0)
    
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()