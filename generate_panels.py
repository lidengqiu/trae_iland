#!/usr/bin/env python3
"""森林数字孪生系统 UI 素材生成器 - 面板边框素材"""

from PIL import Image, ImageDraw, ImageFilter
import math
import os

OUTPUT_DIR = "/workspace/ForestTwinAssets/Sprites/Panels"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def create_panel_frame(width=800, height=200, border_color=(0, 220, 255)):
    """创建面板边框 - 带科技感四角装饰"""
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    corner_size = 30
    border_width = 2
    
    def draw_corner(x, y, direction):
        if direction == 'tl':
            points = [(x, y + corner_size), (x, y), (x + corner_size, y)]
        elif direction == 'tr':
            points = [(x - corner_size, y), (x, y), (x, y + corner_size)]
        elif direction == 'bl':
            points = [(x, y - corner_size), (x, y), (x + corner_size, y)]
        elif direction == 'br':
            points = [(x - corner_size, y), (x, y), (x, y - corner_size)]
        draw.line(points, fill=border_color + (255,), width=border_width)
    
    draw_corner(5, 5, 'tl')
    draw_corner(width - 5, 5, 'tr')
    draw_corner(5, height - 5, 'bl')
    draw_corner(width - 5, height - 5, 'br')
    
    alpha_gradient = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    ag_draw = ImageDraw.Draw(alpha_gradient)
    
    margin = corner_size + 5
    ag_draw.rectangle(
        [margin, margin, width - margin, height - margin],
        outline=border_color + (40,),
        width=1
    )
    
    inner = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    inner_draw = ImageDraw.Draw(inner)
    
    glow_size = 4
    for dx in range(-glow_size, glow_size + 1):
        for dy in range(-glow_size, glow_size + 1):
            if abs(dx) + abs(dy) <= glow_size:
                alpha = 255 * (1 - (abs(dx) + abs(dy)) / (glow_size * 2))
                if alpha > 0:
                    inner_draw.point([width//2 + dx, height//2 + dy], 
                                    fill=border_color + (int(alpha * 0.3),))
    
    img = Image.alpha_composite(img, inner)
    
    img.save(os.path.join(OUTPUT_DIR, "panel_frame.png"))
    print(f"Created: panel_frame.png ({width}x{height})")

def create_card_border(width=600, height=160):
    """创建卡片边框 - 简约风格"""
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    border_color = (0, 200, 240, 180)
    accent_color = (0, 255, 200, 255)
    
    draw.rectangle([2, 2, width-2, height-2], outline=border_color, width=1)
    
    accent_height = 3
    draw.rectangle([2, 2, width-2, 2+accent_height], fill=(0, 255, 200, 200))
    
    corner_len = 15
    line_w = 2
    
    line_color = (0, 255, 200, 255)
    draw.line([(5, 10), (5+corner_len, 10)], fill=line_color, width=line_w)
    draw.line([(5, 10), (5, 10+corner_len)], fill=line_color, width=line_w)
    
    draw.line([(width-5, 10), (width-5-corner_len, 10)], fill=line_color, width=line_w)
    draw.line([(width-5, 10), (width-5, 10+corner_len)], fill=line_color, width=line_w)
    
    draw.line([(5, height-10), (5+corner_len, height-10)], fill=line_color, width=line_w)
    draw.line([(5, height-10), (5, height-10-corner_len)], fill=line_color, width=line_w)
    
    draw.line([(width-5, height-10), (width-5-corner_len, height-10)], fill=line_color, width=line_w)
    draw.line([(width-5, height-10), (width-5, height-10-corner_len)], fill=line_color, width=line_w)
    
    img.save(os.path.join(OUTPUT_DIR, "card_border.png"))
    print(f"Created: card_border.png ({width}x{height})")

def create_title_bar(width=800, height=50):
    """创建标题栏"""
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    bar_color = (0, 180, 220, 200)
    
    draw.rectangle([0, height-3, width, height], fill=bar_color)
    
    for x in range(0, width, 4):
        alpha = int(100 * math.sin(x * math.pi / width))
        if alpha > 0:
            draw.line([(x, height-3), (x, height)], fill=(0, 255, 200, alpha))
    
    draw.line([(0, 0), (width, 0)], fill=(0, 200, 240, 150), width=1)
    
    img.save(os.path.join(OUTPUT_DIR, "title_bar.png"))
    print(f"Created: title_bar.png ({width}x{height})")

def create_tab_background(width=200, height=50, active=True):
    """创建标签页背景"""
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    if active:
        draw.rectangle([0, 0, width-1, height-1], fill=(0, 80, 120, 200))
        draw.rectangle([0, 0, width-1, 3], fill=(0, 255, 200, 255))
    else:
        draw.rectangle([0, 0, width-1, height-1], fill=(20, 40, 60, 150))
        draw.line([(0, height-1), (width, height-1)], fill=(0, 150, 180, 100))
    
    img.save(os.path.join(OUTPUT_DIR, f"tab_{'active' if active else 'inactive'}.png"))
    print(f"Created: tab_{'active' if active else 'inactive'}.png ({width}x{height})")

if __name__ == "__main__":
    create_panel_frame()
    create_card_border()
    create_title_bar()
    create_tab_background(active=True)
    create_tab_background(active=False)
    print("All panels generated!")
