#!/usr/bin/env python3
"""森林数字孪生系统 UI 素材生成器 - 背景素材"""

from PIL import Image, ImageDraw, ImageFilter, ImageFont
import math
import os

OUTPUT_DIR = "/workspace/ForestTwinAssets/Sprites/Backgrounds"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def create_main_background(width=3840, height=2160):
    """创建主背景 - 深色科技风格"""
    img = Image.new('RGBA', (width, height), (0, 0, 0, 255))
    draw = ImageDraw.Draw(img)
    
    for y in range(height):
        r = int(2 + (8 - 2) * y / height)
        g = int(12 + (20 - 12) * y / height)
        b = int(28 + (45 - 28) * y / height)
        for x in range(0, width, 2):
            draw.point([x, y], fill=(r, g, b, 255))
            if x + 1 < width:
                draw.point([x + 1, y], fill=(r, g, b, 255))
    
    overlay = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    overlay_draw = ImageDraw.Draw(overlay)
    
    for i in range(0, height, 60):
        alpha = int(15 * (1 - abs(i - height/2) / (height/2)))
        if alpha > 0:
            overlay_draw.line([(0, i), (width, i)], fill=(0, 200, 255, alpha), width=1)
    
    for i in range(0, width, 60):
        alpha = int(15 * (1 - abs(i - width/2) / (width/2)))
        if alpha > 0:
            overlay_draw.line([(i, 0), (i, height)], fill=(0, 200, 255, alpha), width=1)
    
    img = Image.alpha_composite(img, overlay)
    
    glow = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    glow_draw = ImageDraw.Draw(glow)
    
    cx, cy = width // 2, height // 2
    for radius in range(400, 0, -2):
        alpha = int(8 * (1 - radius / 400))
        if alpha > 0:
            glow_draw.ellipse(
                [cx - radius, cy - radius, cx + radius, cy + radius],
                fill=(0, 255, 200, alpha)
            )
    
    glow = glow.filter(ImageFilter.GaussianBlur(radius=50))
    img = Image.alpha_composite(img, glow)
    
    img.save(os.path.join(OUTPUT_DIR, "main_background.png"))
    print(f"Created: main_background.png ({width}x{height})")

def create_dark_panel_background(width=800, height=200):
    """创建暗色面板背景"""
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    for y in range(height):
        for x in range(0, width, 2):
            progress = y / height
            r = int(5 + 3 * progress)
            g = int(25 + 15 * progress)
            b = int(50 + 30 * progress)
            a = 200
            draw.point([x, y], fill=(r, g, b, a))
            if x + 1 < width:
                draw.point([x + 1, y], fill=(r, g, b, a))
    
    img.save(os.path.join(OUTPUT_DIR, "dark_panel.png"))
    print(f"Created: dark_panel.png ({width}x{height})")

def create_card_background(width=600, height=160):
    """创建卡片背景"""
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    for y in range(height):
        for x in range(0, width, 2):
            progress = y / height
            r = int(8 + 2 * progress)
            g = int(30 + 10 * progress)
            b = int(55 + 20 * progress)
            a = 220
            draw.point([x, y], fill=(r, g, b, a))
            if x + 1 < width:
                draw.point([x + 1, y], fill=(r, g, b, a))
    
    img.save(os.path.join(OUTPUT_DIR, "card_bg.png"))
    print(f"Created: card_bg.png ({width}x{height})")

if __name__ == "__main__":
    create_main_background()
    create_dark_panel_background()
    create_card_background()
    print("All backgrounds generated!")
