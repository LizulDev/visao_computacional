import cv2
import numpy as np 


def main():
 
    img = cv2.imread("./imagens/teclado.png")

    img_cinza = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)

    sobelx_64 = cv2.Sobel(img_cinza, cv2.CV_64F, 1, 0, ksize=1)
    sobelx = cv2.convertScaleAbs(sobelx_64)

    sobely_64 = cv2.Sobel(img_cinza, cv2.CV_64F, 0, 1, ksize=1)
    sobely = cv2.convertScaleAbs(sobely_64)

    sobel_combinado = cv2.addWeighted(sobelx, 0.5, sobely, 0.5, 0)
    
    # Canny 

    img_2 = cv2.imread("./imagens/objetos.png")

    img_cinza_2 = cv2.cvtColor(img_2, cv2.COLOR_RGB2GRAY)

    img_canny = cv2.Canny(img_cinza_2, 100, 200)




    cv2.imshow("Sobel Combinado", sobel_combinado)

    cv2.imshow("Bordas com Canny", img_canny)
    
    cv2.waitKey(0)
    cv2.destroyAllWindows()


    

    

if __name__ == "__main__":
    main()