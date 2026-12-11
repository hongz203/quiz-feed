#!/usr/bin/env python3
"""Convert an image to a 400x300 1-bit C array (main/quiz_image.h).

Output ending in .bin is the raw bitmap served to the board; anything else is a C header.
Usage: python tools/img2bitmap.py input.png [output.h] [--no-dither]
       python tools/img2bitmap.py --sample [output.h]   # render a sample Korean quiz
Requires Pillow. Bit 1 = black pixel, rows packed MSB first.
"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageOps

W, H = 400, 300

def sample() -> Image.Image:
    img = Image.new("L", (W, H), 255)
    d = ImageDraw.Draw(img)
    big = ImageFont.truetype(r"C:\Windows\Fonts\malgunbd.ttf", 34)
    small = ImageFont.truetype(r"C:\Windows\Fonts\malgun.ttf", 24)
    d.rectangle([4, 4, W - 5, H - 5], outline=0, width=3)
    d.text((20, 18), "오늘의 퀴즈", font=big, fill=0)
    d.text((20, 80), "사과 3개와 배 2개가 있어요.", font=small, fill=0)
    d.text((20, 115), "과일은 모두 몇 개일까요?", font=small, fill=0)
    for i, opt in enumerate(["① 4개", "② 5개", "③ 6개"]):
        d.text((30 + i * 120, 200), opt, font=small, fill=0)
    return img

def to_bytes(img: Image.Image, dither: bool) -> bytes:
    img = ImageOps.exif_transpose(img)  # phone photos carry a rotation flag
    img = ImageOps.autocontrast(img.convert("L"), cutoff=1)  # stretch washed-out photos
    img.thumbnail((W, H), Image.LANCZOS)
    canvas = Image.new("L", (W, H), 255)
    canvas.paste(img, ((W - img.width) // 2, (H - img.height) // 2))
    bw = canvas.convert("1", dither=Image.FLOYDSTEINBERG if dither else Image.NONE)
    data = bytearray()
    for y in range(H):
        for xb in range(W // 8):
            b = 0
            for k in range(8):
                if bw.getpixel((xb * 8 + k, y)) == 0:  # black
                    b |= 0x80 >> k
            data.append(b)
    return bytes(data)

def to_header(data: bytes) -> str:
    lines = [", ".join(f"0x{v:02x}" for v in data[i:i + 16]) for i in range(0, len(data), 16)]
    body = ",\n    ".join(lines)
    return f"#pragma once\n#include <stdint.h>\n// {W}x{H}, 1 bit/pixel, bit 1 = black\nstatic const uint8_t quiz_image[{len(data)}] = {{\n    {body}\n}};\n"

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = [a for a in sys.argv[1:] if a.startswith("--")]
    if "--sample" in flags:
        img, out = sample(), (args[0] if args else "main/quiz_image.h")
    elif args:
        img, out = Image.open(args[0]), (args[1] if len(args) > 1 else "main/quiz_image.h")
    else:
        sys.exit(__doc__)
    data = to_bytes(img, "--no-dither" not in flags)
    if out.endswith(".bin"):          # raw 15000 bytes, this is what the board downloads
        open(out, "wb").write(data)
    else:                             # C header, compiled into the firmware as a fallback image
        open(out, "w", encoding="utf-8").write(to_header(data))
    print("wrote", out)

if __name__ == "__main__":
    main()
