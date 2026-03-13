import argparse
from pathlib import Path

import cv2
import numpy as np
import matplotlib.pyplot as plt


def binarizacao_local_pixel(gray: np.ndarray) -> np.ndarray:
    """
    Binarização local por média de vizinhança 3x3 (pixel central + 8 vizinhos).
    Regra:
      - se gray[i,j] >= media(3x3): 255
      - caso contrário: 0

    Bordas: ignora primeira/última linha e coluna para evitar índices fora da imagem.
    """
    if gray.ndim != 2:
        raise ValueError("A imagem precisa estar em tons de cinza (2D).")

    h, w = gray.shape
    out = np.zeros((h, w), dtype=np.uint8)

    for i in range(1, h - 1):
        for j in range(1, w - 1):
            window = gray[i - 1:i + 2, j - 1:j + 2]
            mean_val = float(np.mean(window))
            out[i, j] = 255 if float(gray[i, j]) >= mean_val else 0

    return out


def binarizacao_global_127(gray: np.ndarray) -> np.ndarray:
    _, th = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
    return th


def ensure_gray(img: np.ndarray) -> np.ndarray:
    if img.ndim == 2:
        return img
    return cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)


def save_png(path: Path, img: np.ndarray) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    ok = cv2.imwrite(str(path), img)
    if not ok:
        raise RuntimeError(f"Falha ao salvar imagem em: {path}")


def save_comparison(path: Path, gray: np.ndarray, global_th: np.ndarray, local_th: np.ndarray) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(12, 4))
    plt.subplot(1, 3, 1)
    plt.title("Cinza")
    plt.imshow(gray, cmap="gray")
    plt.axis("off")

    plt.subplot(1, 3, 2)
    plt.title("Global (T=127)")
    plt.imshow(global_th, cmap="gray")
    plt.axis("off")

    plt.subplot(1, 3, 3)
    plt.title("Local (média 3x3)")
    plt.imshow(local_th, cmap="gray")
    plt.axis("off")

    plt.tight_layout()
    plt.savefig(str(path), dpi=200)
    plt.close()


def main() -> int:
    parser = argparse.ArgumentParser(description="Laboratório 02 — Binarização local por média de vizinhança 3x3")
    parser.add_argument("--image", required=True, help="Caminho da imagem de entrada (png/jpg/etc).")
    parser.add_argument("--outdir", default="output", help="Pasta de saída (default: output).")
    parser.add_argument("--outname", default=None, help="Nome base para os arquivos de saída (sem extensão).")
    args = parser.parse_args()

    in_path = Path(args.image)
    if not in_path.exists():
        raise FileNotFoundError(f"Imagem não encontrada: {in_path}")

    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    outname = args.outname or in_path.stem

    img = cv2.imread(str(in_path), cv2.IMREAD_UNCHANGED)
    if img is None:
        raise RuntimeError(f"Falha ao abrir a imagem: {in_path}")

    gray = ensure_gray(img)
    global_th = binarizacao_global_127(gray)
    local_th = binarizacao_local_pixel(gray)

    gray_path = outdir / f"{outname}_gray.png"
    global_path = outdir / f"{outname}_global_127.png"
    local_path = outdir / f"{outname}_local_3x3.png"
    comp_path = outdir / f"{outname}_comparacao.png"

    save_png(gray_path, gray)
    save_png(global_path, global_th)
    save_png(local_path, local_th)
    save_comparison(comp_path, gray, global_th, local_th)

    print("OK! Arquivos gerados:")
    print(f"- Cinza:      {gray_path}")
    print(f"- Global127:  {global_path}")
    print(f"- Local3x3:   {local_path}")
    print(f"- Comparação: {comp_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
