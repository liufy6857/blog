#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 PWA / iOS 主屏图标（与 themes/omom/static/images/logo.svg 同款视觉）。
输出：
  static/icons/pwa/icon-192.png
  static/icons/pwa/icon-512.png
  static/icons/pwa/icon-512-maskable.png
  static/icons/pwa/apple-touch-icon.png (180x180)
依赖：仅 Python 标准库。
"""
import os
import struct
import zlib

OUT = "static/icons/pwa"

# SVG logo: 32x32 viewBox, gradient #3b82f6 -> #2563eb, 白色圆环 r=6.2 stroke=3.2
C0 = (0x3B, 0x82, 0xF6)
C1 = (0x25, 0x63, 0xEB)
R_IN2 = (6.2 - 1.6) ** 2
R_OUT2 = (6.2 + 1.6) ** 2


def write_png(path, width, height, pixels):
    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data +
                struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))

    raw = bytearray()
    for y in range(height):
        raw.append(0)
        raw.extend(pixels[y * width * 4:(y + 1) * width * 4])
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as fh:
        fh.write(png)


def render(size, maskable=False):
    # 圆形安全区内缩放：maskable 也保持完整圆环位于中心 80% 安全区
    scale = 0.86 if maskable else 1.0
    ss = 4
    buf = bytearray(size * size * 4)
    for py in range(size):
        for px in range(size):
            # 渐变按像素中心采样
            ux = (px + 0.5) / size
            uy = (py + 0.5) / size
            t = (ux + uy) / 2.0
            br = C0[0] + (C1[0] - C0[0]) * t
            bg = C0[1] + (C1[1] - C0[1]) * t
            bb = C0[2] + (C1[2] - C0[2]) * t
            hits = 0
            for sy in range(ss):
                for sx in range(ss):
                    x = ((px + (sx + 0.5) / ss) / size - 0.5) * 32.0 / scale
                    y = ((py + (sy + 0.5) / ss) / size - 0.5) * 32.0 / scale
                    d2 = x * x + y * y
                    if R_IN2 <= d2 <= R_OUT2:
                        hits += 1
            a = hits / (ss * ss)
            idx = (py * size + px) * 4
            buf[idx] = int(round(br + (255 - br) * a))
            buf[idx + 1] = int(round(bg + (255 - bg) * a))
            buf[idx + 2] = int(round(bb + (255 - bb) * a))
            buf[idx + 3] = 255
    return bytes(buf)


def main():
    os.makedirs(OUT, exist_ok=True)
    targets = [
        ("icon-192.png", 192, False),
        ("icon-512.png", 512, False),
        ("icon-512-maskable.png", 512, True),
        ("apple-touch-icon.png", 180, False),
    ]
    for name, size, maskable in targets:
        data = render(size, maskable=maskable)
        write_png(os.path.join(OUT, name), size, size, data)
        print(f"wrote {OUT}/{name} ({size}x{size})")


if __name__ == "__main__":
    main()
