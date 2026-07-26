#!/usr/bin/env python3
"""森林数字孪生系统 UI 素材生成器 - 按钮和图标"""

from PIL import Image, ImageDraw, ImageFilter
import math
import os

OUTPUT_DIR = "/workspace/ForestTwinAssets/Sprites/Buttons"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def create_button_normal(width=200, height=50):
    """创建正常状态按钮"""
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    radius = 5
    
    for y in range(height):
        for x in range(width):
            if (x < radius and y < radius) or (x > width-radius-1 and y < radius) or \
               (x < radius and y > height-radius-1) or (x > width-radius-1 and y > height-radius-1):
                corner_dist = min(
                    math.sqrt((x-radius+1)**2 + (y-radius+1)**2),
                    math.sqrt((x-width+radius)**2 + (y-radius+1)**2),
                    math.sqrt((x-radius+1)**2 + (y-height+radius)**2),
                    math.sqrt((x-width+radius)**2 + (y-height+radius)**2)
                )
                if corner_dist > radius:
                    continue
            
            r = int(0 + 5 * y / height)
            g = int(100 + 40 * y / height)
            b = int(150 + 50 * y / height)
            draw.point([x, y], fill=(r, g, b, 220))
    
    glow = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    glow_draw = ImageDraw.Draw(glow)
    
    for x in range(radius, width - radius):
        alpha = int(100 * math.sin((x - radius) * math.pi / (width - 2*radius)))
        glow_draw.point([x, height-1], fill=(0, 255, 200, alpha))
    
    img = Image.alpha_composite(img, glow)
    
    img.save(os.path.join(OUTPUT_DIR, "btn_normal.png"))
    print(f"Created: btn_normal.png ({width}x{height})")

def create_button_hover(width=200, height=50):
    """创建悬停状态按钮"""
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    radius = 5
    
    for y in range(height):
        for x in range(width):
            if (x < radius and y < radius) or (x > width-radius-1 and y < radius) or \
               (x < radius and y > height-radius-1) or (x > width-radius-1 and y > height-radius-1):
                corner_dist = min(
                    math.sqrt((x-radius+1)**2 + (y-radius+1)**2),
                    math.sqrt((x-width+radius)**2 + (y-radius+1)**2),
                    math.sqrt((x-radius+1)**2 + (y-height+radius)**2),
                    math.sqrt((x-width+radius)**2 + (y-height+radius)**2)
                )
                if corner_dist > radius:
                    continue
            
            r = int(0 + 10 * y / height)
            g = int(150 + 50 * y / height)
            b = int(180 + 60 * y / height)
            draw.point([x, y], fill=(r, g, b, 240))
    
    glow = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    glow_draw = ImageDraw.Draw(glow)
    
    for x in range(radius, width - radius):
        alpha = int(200 * math.sin((x - radius) * math.pi / (width - 2*radius)))
        glow_draw.point([x, height-1], fill=(0, 255, 200, alpha))
    
    draw = ImageDraw.Draw(glow)
    glow = glow.filter(ImageFilter.GaussianBlur(radius=2))
    img = Image.alpha_composite(img, glow)
    img = Image.alpha_composite(img, glow)
    
    img.save(os.path.join(OUTPUT_DIR, "btn_hover.png"))
    print(f"Created: btn_hover.png ({width}x{height})")

def create_button_active(width=200, height=50):
    """创建激活状态按钮"""
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    radius = 5
    
    for y in range(height):
        for x in range(width):
            if (x < radius and y < radius) or (x > width-radius-1 and y < radius) or \
               (x < radius and y > height-radius-1) or (x > width-radius-1 and y > height-radius-1):
                corner_dist = min(
                    math.sqrt((x-radius+1)**2 + (y-radius+1)**2),
                    math.sqrt((x-width+radius)**2 + (y-radius+1)**2),
                    math.sqrt((x-radius+1)**2 + (y-height+radius)**2),
                    math.sqrt((x-width+radius)**2 + (y-height+radius)**2)
                )
                if corner_dist > radius:
                    continue
            
            r = int(0 + 15 * y / height)
            g = int(180 + 60 * y / height)
            b = int(120 + 80 * y / height)
            draw.point([x, y], fill=(r, g, b, 255))
    
    border = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    b_draw = ImageDraw.Draw(border)
    b_draw.rectangle([1, 1, width-2, height-2], outline=(0, 255, 200, 200), width=2)
    img = Image.alpha_composite(img, border)
    
    img.save(os.path.join(OUTPUT_DIR, "btn_active.png"))
    print(f"Created: btn_active.png ({width}x{height})")

def create_icon_forest(size=64):
    """创建森林图标"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    cx, cy = size // 2, size // 2
    
    trunk_w = 6
    trunk_h = size // 3
    draw.rectangle([cx-trunk_w//2, cy, cx+trunk_w//2, cy+trunk_h], fill=(139, 90, 43, 255))
    
    tree_w = size // 2
    tree_h = size // 2
    for layer in range(3):
        layer_cy = cy - layer * (tree_h // 3)
        layer_w = tree_w - layer * 8
        layer_h = tree_h // 3 + 5
        draw.polygon([
            (cx, layer_cy - layer_h),
            (cx - layer_w//2, layer_cy),
            (cx + layer_w//2, layer_cy)
        ], fill=(0, 180, 100, 255))
    
    glow = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    glow_draw = ImageDraw.Draw(glow)
    for layer in range(3):
        layer_cy = cy - layer * (tree_h // 3)
        layer_w = tree_w - layer * 8
        layer_h = tree_h // 3 + 5
        glow_draw.polygon([
            (cx, layer_cy - layer_h),
            (cx - layer_w//2, layer_cy),
            (cx + layer_w//2, layer_cy)
        ], outline=(0, 255, 150, 100))
    glow = glow.filter(ImageFilter.GaussianBlur(radius=3))
    img = Image.alpha_composite(img, glow)
    
    img.save(os.path.join(OUTPUT_DIR, "icon_forest.png"))
    print(f"Created: icon_forest.png ({size}x{size})")

def create_icon_data(size=64):
    """创建数据图标"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    cx, cy = size // 2, size // 2
    
    bars = 5
    max_bar_h = size * 0.6
    bar_w = (size * 0.7) // bars
    gap = 3
    
    bar_heights = [0.5, 0.8, 0.6, 0.9, 0.7]
    
    total_w = bars * bar_w + (bars-1) * gap
    start_x = cx - total_w // 2
    
    for i in range(bars):
        bar_h = int(max_bar_h * bar_heights[i])
        x = start_x + i * (bar_w + gap)
        y = cy + max_bar_h // 2 - bar_h
        
        draw.rectangle([x, y, x + bar_w, cy + max_bar_h // 2], 
                      fill=(0, 200, 240, 255))
        
        glow = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        g_draw = ImageDraw.Draw(glow)
        g_draw.rectangle([x, y, x + bar_w, y + 3], fill=(0, 255, 200, 200))
        glow = glow.filter(ImageFilter.GaussianBlur(radius=2))
        img = Image.alpha_composite(img, glow)
    
    img.save(os.path.join(OUTPUT_DIR, "icon_data.png"))
    print(f"Created: icon_data.png ({size}x{size})")

def create_icon_sensor(size=64):
    """创建传感器图标"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    cx, cy = size // 2, size // 2
    
    for ring in range(3, 0, -1):
        r = 8 + ring * 10
        alpha = 100 + ring * 30
        draw.ellipse([cx-r, cy-r, cx+r, cy+r], outline=(0, 220, 255, alpha), width=2)
    
    dot_r = 6
    draw.ellipse([cx-dot_r, cy-dot_r, cx+dot_r, cy+dot_r], fill=(0, 255, 200, 255))
    
    for angle in range(0, 360, 30):
        rad = math.radians(angle)
        r1 = 22
        r2 = 30
        x1 = cx + r1 * math.cos(rad)
        y1 = cy + r1 * math.sin(rad)
        x2 = cx + r2 * math.cos(rad)
        y2 = cy + r2 * math.sin(rad)
        draw.line([(x1, y1), (x2, y2)], fill=(0, 200, 240, 150), width=2)
    
    img.save(os.path.join(OUTPUT_DIR, "icon_sensor.png"))
    print(f"Created: icon_sensor.png ({size}x{size})")

if __name__ == "__main__":
    create_button_normal()
    create_button_hover()
    create_button_active()
    create_icon_forest()
    create_icon_data()
    create_icon_sensor()
    print("All buttons and icons generated!")
