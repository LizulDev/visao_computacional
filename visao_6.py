import cv2 
import numpy as np

try:
    img = cv2.imread("./imagens/sal_e_pimenta.png")

    '''
    1. Carregue a imagem sal_e_pimenta.png e aplique os filtros de Média e 
    Gaussiano com o mesmo tamanho de kernel (ex: 7x7). Explique por que esses filtros lineares 
    apenas "espalham" o ruído em vez de removê-lo completamente.
    '''

    img_mobile_avg = cv2.blur(img, (7, 7))

    img_gauss_filtered = cv2.GaussianBlur(img, (7, 7), 0)

   

    #cv2.imshow("Original", img)

    #cv2.imshow("Tratada com filtro media movel", img_mobile_avg)

    #cv2.imshow("Tratada com filtro Gauss", img_gauss_filtered)
    
    '''2. Aplique o filtro de Mediana na imagem sal_e_pimenta.png. 
    Aumente o tamanho do kernel gradualmente (3, 5, 9). O que acontece com os detalhes finos da imagem 
    conforme o kernel cresce?
    '''

    #img_median_filtered = cv2.medianBlur(img, 3)

    #cv2.imshow("Tratada com filtro mediana", img_median_filtered)

    '''
    3. Realize a binarização na imagen lena.png usando um valor fixo (127) e, em seguida, 
    utilize o método de Otsu. Descreva em quais situações o cálculo automático de Otsu se mostra superior ao valor fixo.
    '''

    img_2 = cv2.imread("./imagens/lena.png")

    img_gray = cv2.cvtColor(img_2, cv2.COLOR_RGB2GRAY)

    ret, threshholded = cv2.threshold(img_gray, 127, 255, cv2.THRESH_BINARY)

    cv2.imshow("Imagem original", img_2)
    
    cv2.imshow("Imagem binaryzada", threshholded)

    #img_bin_median_filtered = cv2.medianBlur(threshholded, 5)

    #cv2.imshow("Imagem binaryzada filtrada", img_bin_median_filtered)



    cv2.waitKey(0)

    cv2.destroyAllWindows()

except FileNotFoundError:
        print("Arquivo não encontrado")






'''
4. Utilize operações morofológicas para tratar a imagem engrenagem.png, 
removendo imperfeições causadas na binarização.'''



    
