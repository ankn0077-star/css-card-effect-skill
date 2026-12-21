#!/usr/bin/env python3
"""卡牌原图轻量后期：亮度、对比度、饱和度、锐化与边缘暗角。

只做像素级后期，不抠图、不拆分部件、不重绘角色造型。
"""

import argparse
from pathlib import Path

from PIL import Image, ImageEnhance, ImageFilter, ImageDraw


def enhance(source: Path, output: Path, brightness: float, contrast: float,
            color: float, sharp: float) -> None:
    im = Image.open(source).convert('RGB')
    im = ImageEnhance.Brightness(im).enhance(brightness)
    im = ImageEnhance.Contrast(im).enhance(contrast)
    im = ImageEnhance.Color(im).enhance(color)
    im = im.filter(ImageFilter.UnsharpMask(radius=1.1, percent=sharp, threshold=3))

    w, h = im.size
    mask = Image.new('L', (w, h), 0)
    draw = ImageDraw.Draw(mask)
    draw.ellipse((-w * 0.18, -h * 0.12, w * 1.18, h * 1.12), fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(radius=w * 0.12))

    darkened = ImageEnhance.Brightness(im).enhance(0.82)
    im = Image.composite(im, darkened, mask)

    output.parent.mkdir(parents=True, exist_ok=True)
    im.save(output, quality=92, subsampling=1)


def main() -> None:
    parser = argparse.ArgumentParser(description='Enhance a source card image for CSS card preview.')
    parser.add_argument('source', type=Path, help='原图路径')
    parser.add_argument('output', type=Path, help='增强版输出路径')
    parser.add_argument('--brightness', type=float, default=1.02)
    parser.add_argument('--contrast', type=float, default=1.07)
    parser.add_argument('--color', type=float, default=1.08)
    parser.add_argument('--sharp', type=float, default=65, help='UnsharpMask 强度百分比')
    args = parser.parse_args()

    enhance(args.source, args.output, args.brightness, args.contrast, args.color, args.sharp)


if __name__ == '__main__':
    main()
