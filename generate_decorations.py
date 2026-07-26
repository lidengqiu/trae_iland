#!/usr/bin/env python3
"""森林数字孪生系统 UI 素材生成器 - 装饰元素"""

from PIL import Image, ImageDraw, ImageFilter
import math
import os

OUTPUT_DIR = "/workspace/ForestTwinAssets/Sprites/Decorations"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def create_glow_line(width=800, height=4):
    """创建发光线条"""
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    for x in range(width):
        progress = x / width
        alpha = int(255 * math.sin(progress * math.pi))
        if alpha > 0:
            draw.point([x, height//2], fill=(0, 255, 200, alpha))
    
    glow = Image.new('RGBA', (width, height*3), (0, 0, 0, 0))
    glow_draw = ImageDraw.Draw(glow)
    
    for x in range(width):
        progress = x / width
        base_alpha = int(255 * math.sin(progress * math.pi))
        for y_offset in range(-height, height+1):
            if y_offset != 0:
                dist = abs(y_offset) / height
                alpha = int(base_alpha * (1 - dist) * 0.5)
                if alpha > 0:
                    glow_draw.point([x, height + y_offset], fill=(0, 255, 200, alpha))
    
    img.save(os.path.join(OUTPUT_DIR, "glow_line.png"))
    print(f"Created: glow_line.png ({width}x{height})")

def create_corner_decoration(size=60):
    """创建四角装饰"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    color = (0, 220, 255, 255)
    accent = (0, 255, 200, 255)
    
    margin = 3
    line_len = size - margin * 2
    line_w = 2
    
    draw.line([(margin, margin + line_len), (margin, margin), (margin + line_len, margin)], 
              fill=color, width=line_w)
    
    dot_size = 3
    draw.ellipse([margin - dot_size, margin - dot_size, margin + dot_size, margin + dot_size], 
                 fill=accent)
    
    inner_line = size // 3
    draw.line([(margin + 10, margin), (margin + 10, margin + inner_line)], 
              fill=accent, width=1)
    draw.line([(margin, margin + 10), (margin + inner_line, margin + 10)], 
              fill=accent, width=1)
    
    img.save(os.path.join(OUTPUT_DIR, "corner_decoration.png"))
    print(f"Created: corner_decoration.png ({size}x{size})")

def create_tech_dot(size=20):
    """创建科技感小圆点"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    cx, cy = size // 2, size // 2
    r = size // 4
    
    draw.ellipse([cx-r, cy-r, cx+r, cy+r], fill=(0, 255, 200, 255))
    
    glow_r = r * 2
    for radius in range(glow_r, r, -1):
        alpha = int(100 * (1 - (radius - r) / (glow_r - r)))
        draw.ellipse([cx-radius, cy-radius, cx+radius, cy+radius], 
                    outline=(0, 255, 200, alpha))
    
    img.save(os.path.join(OUTPUT_DIR, "tech_dot.png"))
    print(f"Created: tech_dot.png ({size}x{size})")

def create_divider_line(width=400, height=20):
    """创建分隔线"""
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    mid_y = height // 2
    
    draw.line([(0, mid_y), (width*0.3, mid_y)], fill=(0, 200, 240, 180), width=1)
    draw.line([(width*0.7, mid_y), (width, mid_y)], fill=(0, 200, 240, 180), width=1)
    
    cx = width // 2
    dot_size = 4
    draw.ellipse([cx-dot_size, mid_y-dot_size, cx+dot_size, mid_y+dot_size], 
                fill=(0, 255, 200, 255))
    
    for i in range(1, 5):
        alpha = max(0, 255 - i * 50)
        offset = i * 30
        if cx - offset > 0:
            draw.point([cx - offset, mid_y], fill=(0, 200, 240, alpha))
        if cx + offset < width:
            draw.point([cx + offset, mid_y], fill=(0, 200, 240, alpha))
    
    img.save(os.path.join(OUTPUT_DIR, "divider_line.png"))
    print(f"Created: divider_line.png ({width}x{height})")

def create_hex_pattern(width=200, height=200):
    """创建六边形科技纹理"""
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    hex_size = 20
    hex_width = hex_size * 2
    hex_height = math.sqrt(3) * hex_size
    
    color = (0, 180, 220, 60)
    accent = (0, 255, 200, 40)
    
    for row in range(0, int(height / hex_height) + 2):
        for col in range(0, int(width / (hex_width * 0.75)) + 2):
            cx = col * hex_width * 0.75
            cy = row * hex_height + (hex_height / 2 if col % 2 else 0)
            
            points = []
            for i in range(6):
                angle = math.pi / 6 + i * math.pi / 3
                px = cx + hex_size * math.cos(angle)
                py = cy + hex_size * math.sin(angle)
                points.append((px, py))
            
            draw.polygon(points, outline=color)
            
            dist = math.sqrt((cx - width/2)**2 + (cy - height/2)**2)
            max_dist = math.sqrt((width/2)**2 + (height/2)**2)
            if dist < max_dist * 0.4:
                for point in points:
                    for dx in range(-1, 2):
                        for dy in range(-1, 2):
                            if abs(dx) + abs(dy) == 1:
                                alpha = int(60 * (1 - dist / (max_dist * 0.4)))
                                if alpha > 0:
                                    draw.point([int(point[0]+dx), int(point[1]+dy)], 
                                              fill=(0, 255, 200, alpha))
    
    img.save(os.path.join(OUTPUT_DIR, "hex_pattern.png"))
    print(f"Created: hex_pattern.png ({width}x{height})")

def create_scan_line(width=400, height=2):
    """创建扫描线效果"""
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    for x in range(width):
        progress = x / width
        alpha = int(200 * math.sin(progress * math.pi) ** 3)
        if alpha > 0:
            for y in range(height):
                draw.point([x, y], fill=(0, 255, 200, alpha))
    
    img.save(os.path.join(OUTPUT_DIR, "scan_line.png"))
    print(f"Created: scan_line.png ({width}x{height})")

if __name__ == "__main__":
    create_glow_line()
    create_corner_decoration()
    create_tech_dot()
    create_divider_line()
    create_hex_pattern()
    create_scan_line()
    print("All decorations generated!")
