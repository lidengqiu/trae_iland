#!/usr/bin/env python3
"""森林数字孪生系统 UI 素材生成器 - 专用图标"""

from PIL import Image, ImageDraw, ImageFilter
import math
import os

OUTPUT_DIR = "/workspace/ForestTwinAssets/Sprites/Icons"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def create_icon_area(size=64):
    """创建面积图标"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    margin = 10
    points = [
        (margin, size - margin),
        (margin + 5, margin),
        (size - margin - 5, margin + 5),
        (size - margin, size - margin)
    ]
    
    draw.polygon(points, outline=(0, 220, 255, 255), width=2)
    draw.polygon(points, fill=(0, 100, 150, 50))
    
    dot_points = [(20, 40), (35, 25), (50, 30), (45, 50)]
    for p in dot_points:
        draw.ellipse([p[0]-2, p[1]-2, p[0]+2, p[1]+2], fill=(0, 255, 200, 255))
    
    img.save(os.path.join(OUTPUT_DIR, "icon_area.png"))
    print(f"Created: icon_area.png ({size}x{size})")

def create_icon_volume(size=64):
    """创建蓄积图标"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    cx, cy = size // 2, size // 2
    
    tree_heights = [0.6, 0.9, 0.5, 0.8, 0.7]
    tree_w = 8
    start_x = 12
    
    for i, h in enumerate(tree_heights):
        x = start_x + i * 10
        tree_h = int(size * 0.5 * h)
        y = size - 15 - tree_h
        
        points = [(x, y), (x - tree_w, size - 15), (x + tree_w, size - 15)]
        draw.polygon(points, fill=(0, 180, 120, 255))
        draw.polygon(points, outline=(0, 255, 200, 150))
    
    draw.line([(5, size-15), (size-5, size-15)], fill=(0, 200, 240, 200), width=2)
    
    img.save(os.path.join(OUTPUT_DIR, "icon_volume.png"))
    print(f"Created: icon_volume.png ({size}x{size})")

def create_icon_growth(size=64):
    """创建生长量图标"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    bars = [0.3, 0.5, 0.4, 0.7, 0.6, 0.8, 0.9]
    max_h = size * 0.55
    bar_w = 6
    gap = 2
    
    total_w = len(bars) * bar_w + (len(bars) - 1) * gap
    start_x = (size - total_w) // 2
    base_y = size - 12
    
    for i, h in enumerate(bars):
        bar_h = int(max_h * h)
        x = start_x + i * (bar_w + gap)
        y = base_y - bar_h
        
        draw.rectangle([x, y, x + bar_w, base_y], fill=(0, 200, 150, 255))
    
    if i > 0 and h > bars[i-1]:
        draw.line([(x + bar_w//2, y - 5), (x + bar_w//2, y)], fill=(0, 255, 200, 255), width=2)
        draw.polygon([
            (x + bar_w//2 - 3, y - 2),
            (x + bar_w//2 + 3, y - 2),
            (x + bar_w//2, y - 7)
        ], fill=(0, 255, 200, 255))
    
    img.save(os.path.join(OUTPUT_DIR, "icon_growth.png"))
    print(f"Created: icon_growth.png ({size}x{size})")

def create_icon_carbon(size=64):
    """创建碳储量图标"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    cx, cy = size // 2, size // 2
    
    atom_r = 12
    nucleus_r = 5
    
    for angle in range(0, 360, 60):
        rad = math.radians(angle)
        ellipse_cx = cx + 8 * math.cos(rad)
        ellipse_cy = cy + 8 * math.sin(rad)
        
        draw.ellipse([cx-atom_r, cy-atom_r, cx+atom_r, cy+atom_r], 
                    outline=(0, 220, 255, 200))
    
    draw.ellipse([cx-nucleus_r, cy-nucleus_r, cx+nucleus_r, cy+nucleus_r], 
                fill=(0, 255, 200, 255))
    
    glow = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    g_draw = ImageDraw.Draw(glow)
    for angle in range(0, 360, 30):
        rad = math.radians(angle)
        x = cx + 18 * math.cos(rad)
        y = cy + 18 * math.sin(rad)
        g_draw.ellipse([x-2, y-2, x+2, y+2], fill=(0, 255, 200, 150))
    glow = glow.filter(ImageFilter.GaussianBlur(radius=2))
    img = Image.alpha_composite(img, glow)
    
    img.save(os.path.join(OUTPUT_DIR, "icon_carbon.png"))
    print(f"Created: icon_carbon.png ({size}x{size})")

def create_icon_species(size=64):
    """创建树种图标"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    trees = [
        (15, 40, 12, (0, 180, 100)),
        (35, 30, 14, (0, 200, 120)),
        (50, 42, 10, (0, 160, 90))
    ]
    
    for tx, ty, tw, color in trees:
        points = [
            (tx, ty - tw),
            (tx - tw, ty + tw),
            (tx + tw, ty + tw)
        ]
        draw.polygon(points, fill=color + (255,))
        draw.line([(tx, ty + tw), (tx, ty + tw + 6)], fill=(139, 90, 43, 255), width=3)
    
    draw.line([(5, size-5), (size-5, size-5)], fill=(0, 200, 240, 200), width=2)
    
    img.save(os.path.join(OUTPUT_DIR, "icon_species.png"))
    print(f"Created: icon_species.png ({size}x{size})")

def create_icon_age(size=64):
    """创建林龄图标"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    cx, cy = size // 2, size // 2
    
    tree_rings = 6
    for ring in range(tree_rings, 0, -1):
        r = ring * 4
        alpha = 80 + ring * 25
        draw.ellipse([cx-r, cy-r, cx+r, cy+r], 
                    outline=(0, 220, 255, alpha), width=2)
    
    for angle in range(0, 360, 45):
        rad = math.radians(angle)
        x = cx + (tree_rings * 4 + 4) * math.cos(rad)
        y = cy + (tree_rings * 4 + 4) * math.sin(rad)
        draw.line([(cx, cy), (x, y)], fill=(0, 200, 240, 80), width=1)
    
    img.save(os.path.join(OUTPUT_DIR, "icon_age.png"))
    print(f"Created: icon_age.png ({size}x{size})")

def create_icon_location(size=64):
    """创建定位图标"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    cx, cy = size // 2, size // 2
    
    r = 18
    draw.ellipse([cx-r, cy-r, cx+r, cy+r], outline=(0, 220, 255, 200), width=2)
    
    for ring in range(2):
        rr = r + 5 + ring * 6
        alpha = 100 - ring * 40
        draw.ellipse([cx-rr, cy-rr, cx+rr, cy+rr], outline=(0, 255, 200, alpha), width=1)
    
    dot_r = 4
    draw.ellipse([cx-dot_r, cy-dot_r, cx+dot_r, cy+dot_r], fill=(0, 255, 200, 255))
    
    img.save(os.path.join(OUTPUT_DIR, "icon_location.png"))
    print(f"Created: icon_location.png ({size}x{size})")

if __name__ == "__main__":
    create_icon_area()
    create_icon_volume()
    create_icon_growth()
    create_icon_carbon()
    create_icon_species()
    create_icon_age()
    create_icon_location()
    print("All icons generated!")
