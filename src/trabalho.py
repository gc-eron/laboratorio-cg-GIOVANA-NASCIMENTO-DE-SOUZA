import cv2
import numpy as np
import streamlit as st
from PIL import Image

st.title("Trabalho de Computação Gráfica")

foto = Image.open("imagens/foto3.jpg").convert("RGB")
img = np.array(foto)

# 1. Brilho
st.header("1. Brilho")

fator = st.slider("Brilho", 0.0, 2.0, 1.0)

brilho = img.astype(float) * fator

brilho =np.clip(brilho, 0, 255).astype(np.uint8)

st.image(brilho, caption="Brilho")

# 2. Negativo
st.header("2. Negativo")

negativo = 255 - img

st.image(negativo, caption="Negativo")

# 3. Recorte
st.header("3. Recorte")

altura, largura = img.shape[0], img.shape[1]

y = st.slider("y", 0, altura -1, altura // 4)
x = st.slider("x", 0, largura -1, largura // 4)
t = st.slider("tamanho", 10, min(altura, largura), min(altura, largura) // 3)

recorte = img[y:y+t, x:x+t]

st.image(recorte, caption="Recorte")

# 4. Espelhamento
st.header("4. Espelhamento")

horizontal = img[:, ::-1]

vertical = img[::-1, :]

col1, col2 = st.columns(2)

col1.image(horizontal, caption="Espelhamento horizontal")
col2.image(vertical, caption="Espelhamento vertical")

# 5. Troca de Cor
st.header("5. Troca de cor")

hsv = cv2.cvtColor(img, cv2.COLOR_RGB2HSV)

giro = st.slider("Giro da cor", 0, 360, 120)

h = hsv[:, :, 0].astype(int)
h = (h + giro // 2) % 180

hsv[:, :, 0] = h

nova = cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB)

st.image(nova, caption="Troca de cor")