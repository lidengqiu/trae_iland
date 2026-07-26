#!/usr/bin/env python3
"""森林数字孪生系统 UI 素材生成器 - 图表框架"""

from PIL import Image, ImageDraw, ImageFilter
import math
import os

OUTPUT_DIR = "/workspace/ForestTwinAssets/Sprites/Charts"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def create_donut_chart_frame(size=400):
    """创建环形图框架"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    cx, cy = size // 2, size // 2
    outer_r = size * 0.42
    inner_r = size * 0.25
    border_w = 3
    
    for ring in range(3):
        r = outer_r + ring * 8
        draw.ellipse([cx-r, cy-r, cx+r, cy+r], 
                    outline=(0, 180, 220, 80), width=1)
    
    for ring in range(3):
        r = inner_r - ring * 8
        if r > 0:
            draw.ellipse([cx-r, cy-r, cx+r, cy+r], 
                        outline=(0, 180, 220, 80), width=1)
    
    for angle in range(0, 360, 15):
        rad = math.radians(angle)
        x1 = cx + (inner_r - 15) * math.cos(rad)
        y1 = cy + (inner_r - 15) * math.sin(rad)
        x2 = cx + (outer_r + 15) * math.cos(rad)
        y2 = cy + (outer_r + 15) * math.sin(rad)
        draw.line([(x1, y1), (x2, y2)], fill=(0, 150, 180, 30), width=1)
    
    for i in range(8):
        angle1 = math.radians(i * 45)
        angle2 = math.radians(i * 45 + 3)
        
        r1 = inner_r - 5
        r2 = outer_r + 5
        
        x1 = cx + r1 * math.cos(angle1)
        y1 = cy + r1 * math.sin(angle1)
        x2 = cx + r2 * math.cos(angle1)
        y2 = cy + r2 * math.sin(angle1)
        
        draw.line([(x1, y1), (x2, y2)], fill=(0, 255, 200, 150), width=2)
    
    img.save(os.path.join(OUTPUT_DIR, "donut_chart_frame.png"))
    print(f"Created: donut_chart_frame.png ({size}x{size})")

def create_radar_chart_frame(size=350):
    """创建雷达图框架"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    cx, cy = size // 2, size // 2
    max_r = size * 0.4
    levels = 5
    axes = 6
    
    for level in range(1, levels + 1):
        r = max_r * level / levels
        points = []
        for i in range(axes):
            angle = -math.pi / 2 + i * 2 * math.pi / axes
            x = cx + r * math.cos(angle)
            y = cy + r * math.sin(angle)
            points.append((x, y))
        points.append(points[0])
        draw.polygon(points, outline=(0, 180, 220, 100))
    
    for i in range(axes):
        angle = -math.pi / 2 + i * 2 * math.pi / axes
        x = cx + max_r * math.cos(angle)
        y = cy + max_r * math.sin(angle)
        draw.line([(cx, cy), (x, y)], fill=(0, 180, 220, 100), width=1)
    
    glow = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    glow_draw = ImageDraw.Draw(glow)
    for i in range(axes):
        angle = -math.pi / 2 + i * 2 * math.pi / axes
        x = cx + max_r * math.cos(angle)
        y = cy + max_r * math.sin(angle)
        glow_draw.line([(cx, cy), (x, y)], fill=(0, 255, 200, 30), width=8)
    glow = glow.filter(ImageFilter.GaussianBlur(radius=3))
    img = Image.alpha_composite(img, glow)
    
    img.save(os.path.join(OUTPUT_DIR, "radar_chart_frame.png"))
    print(f"Created: radar_chart_frame.png ({size}x{size})")

def create_bar_chart_background(width=350, height=200):
    """创建柱状图背景"""
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    margin_left = 40
    margin_right = 20
    margin_top = 20
    margin_bottom = 30
    
    chart_w = width - margin_left - margin_right
    chart_h = height - margin_top - margin_bottom
    
    for i in range(6):
        y = margin_top + chart_h * i / 5
        draw.line([(margin_left, y), (width - margin_right, y)], 
                 fill=(0, 150, 180, 40), width=1)
    
    for i in range(6):
        x = margin_left + chart_w * i / 5
        draw.line([(x, margin_top), (x, height - margin_bottom)], 
                 fill=(0, 150, 180, 20), width=1)
    
    draw.line([(margin_left, margin_top), (margin_left, height - margin_bottom)], 
             fill=(0, 200, 240, 150), width=2)
    draw.line([(margin_left, height - margin_bottom), (width - margin_right, height - margin_bottom)], 
             fill=(0, 200, 240, 150), width=2)
    
    img.save(os.path.join(OUTPUT_DIR, "bar_chart_bg.png"))
    print(f"Created: bar_chart_bg.png ({width}x{height})")

def create_line_chart_background(width=350, height=200):
    """创建折线图背景"""
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    margin_left = 40
    margin_right = 20
    margin_top = 20
    margin_bottom = 30
    
    chart_w = width - margin_left - margin_right
    chart_h = height - margin_top - margin_bottom
    
    for i in range(5):
        y = margin_top + chart_h * i / 4
        draw.line([(margin_left, y), (width - margin_right, y)], 
                 fill=(0, 150, 180, 50), width=1)
    
    for i in range(8):
        x = margin_left + chart_w * i / 7
        draw.line([(x, margin_top), (x, height - margin_bottom)], 
                 fill=(0, 150, 180, 25), width=1)
    
    draw.line([(margin_left, margin_top), (margin_left, height - margin_bottom)], 
             fill=(0, 200, 240, 150), width=2)
    draw.line([(margin_left, height - margin_bottom), (width - margin_right, height - margin_bottom)], 
             fill=(0, 200, 240, 150), width=2)
    
    img.save(os.path.join(OUTPUT_DIR, "line_chart_bg.png"))
    print(f"Created: line_chart_bg.png ({width}x{height})")

def create_gauge_frame(size=250):
    """创建仪表盘框架"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    cx, cy = size // 2, size // 2
    r_outer = size * 0.4
    r_inner = size * 0.28
    
    for ring in range(3):
        r = r_outer + ring * 5
        bbox = [cx-r, cy-r, cx+r, cy+r]
        draw.arc(bbox, start=180, end=360, fill=(0, 180, 220, 80), width=1)
    
    for ring in range(3):
        r = r_inner - ring * 5
        if r > 0:
            bbox = [cx-r, cy-r, cx+r, cy+r]
            draw.arc(bbox, start=180, end=360, fill=(0, 180, 220, 80), width=1)
    
    for angle in range(180, 361, 10):
        rad = math.radians(angle)
        x1 = cx + (r_inner - 10) * math.cos(rad)
        y1 = cy + (r_inner - 10) * math.sin(rad)
        x2 = cx + (r_outer + 10) * math.cos(rad)
        y2 = cy + (r_outer + 10) * math.sin(rad)
        draw.line([(x1, y1), (x2, y2)], fill=(0, 150, 180, 30), width=1)
    
    glow = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    glow_draw = ImageDraw.Draw(glow)
    bbox = [cx-r_outer, cy-r_outer, cx+r_outer, cy+r_outer]
    glow_draw.arc(bbox, start=180, end=360, fill=(0, 255, 200, 100), width=6)
    glow = glow.filter(ImageFilter.GaussianBlur(radius=4))
    img = Image.alpha_composite(img, glow)
    
    img.save(os.path.join(OUTPUT_DIR, "gauge_frame.png"))
    print(f"Created: gauge_frame.png ({size}x{size})")

if __name__ == "__main__":
    create_donut_chart_frame()
    create_radar_chart_frame()
    create_bar_chart_background()
    create_line_chart_background()
    create_gauge_frame()
    print("All chart frames generated!")
