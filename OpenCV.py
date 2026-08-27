import cv2 as cv

# Nome do arquivo da imagem (ajuste se o nome for diferente)
imagem= "abelha.jpg"

# Carrega a imagem
src = cv.imread(imagem, cv.IMREAD_COLOR)

# Reduz ruído aplicando um leve desfoque Gaussiano
src_blur = cv.GaussianBlur(src, (3, 3), 0)

# Converte a imagem para escala de cinza (o Laplaciano trabalha em 1 canal)
src_gray = cv.cvtColor(src_blur, cv.COLOR_BGR2GRAY)

# Configurações do operador Laplaciano
ddepth = cv.CV_16S   # usamos 16 bits para não perder valores negativos
kernel_size = 3

# Aplica o operador de Laplace
dst = cv.Laplacian(src_gray, ddepth, ksize=kernel_size)

# Converte o resultado de volta para 8 bits (0-255), formato exibível
abs_dst = cv.convertScaleAbs(dst)

# Mostra a imagem original e o resultado lado a lado
cv.imshow("Imagem Original", src)
cv.imshow("Bordas - Laplaciano", abs_dst)

# Espera até você apertar qualquer tecla pra fechar as janelas
cv.waitKey(0)
cv.destroyAllWindows()