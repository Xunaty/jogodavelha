from flask import Flask, request, send_file, jsonify
from flask_cors import CORS
import tensorflow as tf
import numpy as np
from PIL import Image
import base64
import io
import os
import time

app = Flask(__name__)
CORS(app)

gestos = ['pedra', 'papel', 'tesoura']

# carregar modelo
# so carrega se ja tiver treinado no colab senao a captura nao abre
modelo = None
if os.path.exists('modelo_pedra_papel_tesoura.h5'):
    modelo = tf.keras.models.load_model('modelo_pedra_papel_tesoura.h5')

# ordem alfabetica que o flow_from_directory usou no treino
classes = ['papel', 'pedra', 'tesoura']


@app.route('/')
def inicio():
    return send_file('captura.html')


@app.route('/salvar', methods=['POST'])
def salvar():
    dados = request.json
    gesto = dados['gesto']
    pasta = dados['pasta']

    # so aceita os nomes certos pra nao salvar em pasta errada
    if gesto not in gestos or pasta not in ['treino', 'teste']:
        return {'erro': 'gesto ou pasta invalido'}, 400

    caminho = 'fotos/' + pasta + '/' + gesto
    os.makedirs(caminho, exist_ok=True)

    imagem = base64.b64decode(dados['imagem'].split(',')[1])
    nome = caminho + '/' + gesto + '_' + str(time.time()) + '.jpg'
    arquivo = open(nome, 'wb')
    arquivo.write(imagem)
    arquivo.close()

    total = len(os.listdir(caminho))
    return {'total': total}


@app.route('/jogar', methods=['POST'])
def jogar():
    if modelo is None:
        return {'erro': 'modelo nao encontrado'}, 500

    dados = request.json
    imagem = base64.b64decode(dados['imagem'].split(',')[1])

    # deixa a imagem igual a do treino 150x150 e dividida por 255
    img = Image.open(io.BytesIO(imagem)).convert('RGB')
    img = img.resize((150, 150), Image.NEAREST)
    entrada = np.array(img) / 255.0
    entrada = np.expand_dims(entrada, axis=0)

    predicao = modelo.predict(entrada)
    indice = int(np.argmax(predicao))

    return jsonify({
        'gesto': classes[indice],
        'confianca': float(predicao[0][indice]),
        'probabilidades': {
            'papel': float(predicao[0][0]),
            'pedra': float(predicao[0][1]),
            'tesoura': float(predicao[0][2])
        }
    })


if __name__ == '__main__':
    # a porta 5000 no mac ja e usada pelo airplay
    app.run(debug=True, port=5001)
