from PIL import Image
import zipfile
import io
import os

# a mao fica na parte de baixo do quadrado, entao corta o rosto e quase todo o fundo
# a foto tem 300x300 e o recorte vai de x 45 a 255 e de y 90 a 300 (210x210)
# o jogo.html corta essa mesma regiao na hora de jogar
caixa = (45, 90, 255, 300)

zip_saida = zipfile.ZipFile('fotos.zip', 'w')

for pasta in ['treino', 'teste']:
    for gesto in ['pedra', 'papel', 'tesoura']:
        caminho = 'fotos/' + pasta + '/' + gesto
        for arquivo in os.listdir(caminho):
            if not arquivo.endswith('.jpg'):
                continue
            img = Image.open(caminho + '/' + arquivo).convert('RGB')
            img = img.resize((300, 300)).crop(caixa)
            dados = io.BytesIO()
            img.save(dados, 'JPEG', quality=95)
            zip_saida.writestr(caminho + '/' + arquivo, dados.getvalue())

zip_saida.close()
print('fotos.zip pronto com as fotos recortadas')
