#!/usr/bin/env python3
"""Foto di gruppo Giunta: toglie la scritta social (ritaglio sopra la scritta), alza risoluzione, pulisce e corregge i colori."""
import sys, os, cv2, numpy as np
src, dst = sys.argv[1], sys.argv[2]
im = cv2.imread(src)
im = im[:440, :, :]                                   # sopra la scritta "comune.pordenone"
im = cv2.resize(im, None, fx=2, fy=2, interpolation=cv2.INTER_LANCZOS4)
lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(np.float32)
L, A, B = cv2.split(lab)
# 1) macchie di colore da compressione JPEG: si lisciano solo i canali del colore
A = cv2.bilateralFilter(A, 0, 6, 9); B = cv2.bilateralFilter(B, 0, 6, 9)
A = cv2.GaussianBlur(A, (0, 0), 1.2); B = cv2.GaussianBlur(B, (0, 0), 1.2)
# 2) rumore di luminanza: leggero, per non cerare i volti
L8 = np.clip(L, 0, 255).astype(np.uint8)
L = cv2.fastNlMeansDenoising(L8, None, 4, 5, 15).astype(np.float32)
# 3) colori piu' vivi: i neutri (bianchi, grigi, pareti) restano neutri, i colori veri guadagnano
a, b = A - 128, B - 128
chroma = np.sqrt(a * a + b * b)
boost = 1 + 0.30 * np.clip((chroma - 6) / 30, 0, 1)
A, B = 128 + a * boost, 128 + b * boost
# 4) contrasto: curva a S morbida sulla luminanza
lf = np.clip(L / 255, 0, 1)
lf = lf + 0.20 * (lf - 0.5) * (1 - np.abs(2 * lf - 1)) * 2
lf = np.clip(lf, 0, 1) ** 0.95
L = lf * 255
# 5) nitidezza solo sulla luminanza (niente aloni colorati)
blur = cv2.GaussianBlur(L, (0, 0), 1.8)
L = np.clip(L + 0.65 * (L - blur), 0, 255)
lab = cv2.merge([L, np.clip(A, 0, 255), np.clip(B, 0, 255)]).astype(np.uint8)
out = cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)
cv2.imwrite(dst, out, [cv2.IMWRITE_JPEG_QUALITY, 84, cv2.IMWRITE_JPEG_PROGRESSIVE, 1, cv2.IMWRITE_JPEG_OPTIMIZE, 1])
print(out.shape, os.path.getsize(dst))
