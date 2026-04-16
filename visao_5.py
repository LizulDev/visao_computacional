import cv2

#img = cv2.imread('./imagens/unoesc.png')

img2 = cv2.imread('./imagens/cores.png')

new_img = cv2.add(img2, (100, 20, 0))

#img = cv2.merge((21, 10, 128))

cv2.imshow('IMAGEM 1 E 2 MESCLADAS', new_img)

cv2.waitKey(0)

cv2.destroyAllWindows()