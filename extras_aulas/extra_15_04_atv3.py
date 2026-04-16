import cv2
import numpy as np

'''
    Utilize uma imagem sudoku.png. Aplique o a limiarização global e a limiarização adaptativa e compare qual método preservou melhor a legibilidade do texto. Por que isso ocorre? <- 2



'''


def main():

    img = cv2.imread("./imagens/sudoku.png") #[].jpg [].jpeg [].png 

    img_cinza = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    if img is None:
        print("imagem não encontrada!")
    
    metodo = cv2.THRESH_BINARY 
    #1

    ret, imgBin = cv2.threshold(img, 128, 255, metodo)

    img_adaptativa = cv2.adaptiveThreshold(img_cinza, 
                                           255, 
                                           cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                           cv2.THRESH_BINARY, 
                                           31, 
                                           5)

    cv2.imshow("IMagem 1", img)
    cv2.imshow("IMagem binarizada", imgBin)
    cv2.imshow("IMagem binarizacao adaptativa", img_adaptativa)

    
    cv2.waitKey(0)
    
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()