# Pedra, Papel e Tesoura com Rede Convolucional

Trabalho final de Inteligência Computacional, Engenharia de Software, UEPA
(Parauapebas), 2026.

Um jogo de pedra, papel e tesoura em que a webcam tira a foto da mão, uma rede
neural convolucional (CNN) reconhece o gesto e o computador joga contra você,
com placar.

## Como funciona

1. O `jogo.html` abre a webcam, faz a contagem e tira a foto só do quadrado
   tracejado, onde fica a mão.
2. A foto vai em base64 pro backend em Flask, na rota `/jogar` do `app.py`.
3. O backend deixa a foto em 150x150, divide os pixels por 255 e passa pro
   modelo.
4. O modelo devolve a chance de cada gesto; o front mostra o que a IA viu,
   sorteia a jogada do computador e atualiza o placar.

## Arquivos

| Arquivo | O que é |
| --- | --- |
| `treino_pedra_papel_tesoura.ipynb` | notebook do Colab que treina a rede |
| `modelo_pedra_papel_tesoura.h5` | modelo treinado (versão 3) |
| `app.py` | backend em Flask, com as rotas `/jogar` e `/salvar` |
| `jogo.html` | o jogo |
| `captura.html` | página usada pra tirar as fotos da minha mão pela webcam |
| `recortar.py` | recorta só a região da mão das fotos e gera o `fotos.zip` que vai pro Colab |
| `fotos/` | fotos minhas: `treino/` (200 de cada gesto) e `teste/` (20 de cada, de outro dia) |
| `requirements.txt` | bibliotecas do backend |

## A base de dados

A base pública
[drgfreeman/rockpaperscissors](https://www.kaggle.com/datasets/drgfreeman/rockpaperscissors),
do Kaggle, tem 2.188 fotos de mão em fundo verde. Ela entra junto com 600 fotos
da minha mão tiradas pela webcam, porque no jogo a mão aparece de frente, com
a pessoa e a parede atrás, e só com o Kaggle a rede errava. O notebook junta as
duas numa pasta por gesto e separa 80% pra treino (2.231 fotos) e 20% pra
validação (557). O teste usa 60 fotos minhas de outra sessão, que a rede nunca
vê no treino.

## A rede

Quatro blocos de `Conv2D` com `MaxPooling2D` (32, 64, 128 e 128 filtros),
depois `Flatten`, `Dense(512)`, `Dropout(0.5)` e `Dense(3, softmax)`. São 3,4
milhões de parâmetros, treinados por 15 épocas com Adam, lote de 32 e aumento
de dados (rotação, zoom, deslocamento, brilho e espelhamento).

## Resultados

| Versão | O que mudou | Validação | Teste |
| --- | --- | --- | --- |
| v1 | 300 fotos minhas, na parede branca | 99,6% | 66,7% |
| v2 | 600 fotos, com outro fundo | 98,2% | 48,3% |
| v3 | as mesmas 600, recortadas só na região da mão | 99,3% | 53,3% |

O teste é pequeno e tem uma tesoura feita de frente, um jeito que nenhuma
versão viu no treino, então a versão final foi escolhida jogando. A v3 ficou
porque, sem o rosto e quase sem fundo, a mão vira a maior parte da imagem que a
rede recebe.

## Como rodar

Use o Python 3.13, a mesma versão do Colab em que o modelo foi treinado.

```bash
python3.13 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Com o backend rodando em `http://127.0.0.1:5001`, abra o `jogo.html` pelo Live
Server do VS Code (botão direito > Open with Live Server) e permita a câmera.
Coloque a mão dentro do quadrado tracejado e clique em JOGAR.

No Mac a porta 5000 é usada pelo AirPlay, por isso o backend usa a 5001.

## Como treinar de novo

1. Rode `python recortar.py` pra gerar o `fotos.zip` com as fotos recortadas.
2. Abra o notebook no Colab com GPU, arraste o `fotos.zip` pra pasta de
   arquivos e rode tudo.
3. Baixe o `modelo_pedra_papel_tesoura.h5` que o notebook salva e coloque ao
   lado do `app.py`.
