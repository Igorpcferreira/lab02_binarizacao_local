# Laboratório 02 — Binarização Local por Média de Vizinhança (3x3)

Este projeto implementa a **binarização local pixel-a-pixel** usando uma janela **3×3** (vizinhança N8 + pixel central),
comparando com a **binarização global** do OpenCV (`cv2.threshold`) com limiar fixo **127**.

## ✅ Requisitos
- Python 3.8+
- Dependências:
  - `opencv-python`
  - `numpy`
  - `matplotlib`

Instalação:
```bash
pip install -r requirements.txt
```

## 📥 Entrada
Coloque uma imagem (preferencialmente em tons de cinza) em `input/`.
Exemplos de nomes:
- `input/imagem.png`
- `input/imagem.jpg`

> Se a imagem estiver colorida, o programa converte para tons de cinza automaticamente.

## ▶️ Executar
Na raiz do projeto:
```bash
python src/main.py --image input/imagem.png
```

Opcionalmente, você pode definir o nome base de saída:
```bash
python src/main.py --image input/imagem.png --outname resultado
```

## 📤 Saídas
Os arquivos são gerados em `output/`:
- `*_gray.png` (imagem em cinza)
- `*_global_127.png` (binarização global com limiar 127)
- `*_local_3x3.png` (binarização local 3x3)
- `*_comparacao.png` (figura lado a lado: cinza / global / local)

## 🧠 Regra da binarização local (3x3)
Para cada pixel central **P(i,j)** (ignorando bordas), calcula-se a média dos **9 pixels** da janela 3×3 (central + 8 vizinhos):

- Se `P(i,j) >= média(3x3)` → saída = **255**
- Caso contrário → saída = **0**

### Tratamento de bordas
Para evitar acessar índices negativos ou fora da imagem, este laboratório **ignora**:
- primeira e última linha
- primeira e última coluna

(ou seja, processa apenas `1..H-2` e `1..W-2`).

## 🧪 Dica para evidências (prints)
- Print do terminal executando o script e mostrando caminhos de entrada/saída.
- Print/visualização da figura `*_comparacao.png` mostrando **global x local** lado a lado.

---
Autor: Igor Ferreira
