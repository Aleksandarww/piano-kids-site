#!/usr/bin/env python3
"""Isečci iz pravih snimaka ekrana za korake metode (v2/img/step-N-<fr|en>.webp/.jpg). Pokretanje iz korena repoa."""
from PIL import Image
# (snimak, x0, y0, x1, y1) u originalu 1100x506; svi isečci 4:3
STEPS = [('03', 322, 160, 762, 490),   # 1: upaljena dirka (Do) sa stazom od note
         ('05', 495, 160, 935, 490),   # 2: prsti označeni, nota svira (Sol)
         ('03', 250, 0, 690, 330)]     # 3: notni sistem sa ključem sol
for lang in ('fr', 'en'):
    for i, (s, x0, y0, x1, y1) in enumerate(STEPS, 1):
        im = Image.open(f'assets/shot-{lang}-{s}.jpg').convert('RGB').crop((x0, y0, x1, y1))
        im = im.resize((880, 660), Image.LANCZOS)
        im.save(f'v2/img/step-{i}-{lang}.webp', quality=82, method=6)
        im.save(f'v2/img/step-{i}-{lang}.jpg', quality=84, optimize=True, progressive=True)
