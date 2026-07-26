#!/usr/bin/env python3
"""森林数字孪生系统 UI 素材生成器 - Unity 导入文件"""

import os
import json
import uuid

OUTPUT_DIR = "/workspace/ForestTwinAssets"

def create_unity_meta():
    """创建 Unity meta 文件"""
    
    meta_template = '''fileFormatVersion: 2
guid: __GUID__
TextureImporter:
  internalIDToNameTable: []
  externalObjects: {}
  serializedVersion: 12
  mipmaps:
    mipMapMode: 0
    enableMipMap: 0
    sRGBTexture: 1
    linearTexture: 0
    fadeOut: 0
    borderMipMap: 0
    mipMapsPreserveCoverage: 0
    alphaTestReferenceValue: 0.5
    mipMapFadeDistanceStart: 1
    mipMapFadeDistanceEnd: 3
  bumpmap:
    convertToNormalMap: 0
    externalNormalMap: 0
    heightScale: 0.25
    normalMapFilter: 0
  isReadable: 0
  streamingMipmaps: 0
  streamingMipmapsPriority: 0
  vTOnly: 0
  ignoreMipmapLimit: 0
  grayScaleToAlpha: 0
  generateCubemap: 6
  cubemapConvolution: 0
  seamlessCubemap: 0
  textureFormat: 1
  maxTextureSize: 2048
  textureSettings:
    filterMode: 1
    aniso: 0
    mipBias: 0
    wrapU: 1
    wrapV: 1
    wrapW: 1
  nPOTScale: 0
  lightmap: 0
  compressionQuality: 50
  spriteMode: 1
  spriteExtrude: 1
  spriteMeshType: 1
  alignment: 0
  spritePivot: {x: 0.5, y: 0.5}
  spritePixelsToUnits: 100
  spriteBorder: {x: 0, y: 0, z: 0, w: 0}
  spriteGenerateFallbackPhysicsShape: 1
  alphaUsage: 1
  alphaIsTransparency: 1
  spriteTessellationDetail: -1
  textureType: 8
  textureShape: 1
  singleChannelComponent: 0
  flipbookRows: 1
  flipbookColumns: 1
  maxTextureSizeSet: 0
  compressionQualitySet: 0
  textureFormatSet: 0
  ignorePngGamma: 0
  applyGammaDecoding: 0
  swizzle: 50462976
  cookieLightType: 0
platformSettings:
- serializedVersion: 3
  buildTarget: DefaultTexturePlatform
  maxTextureSize: 2048
  resizeAlgorithm: 0
  textureFormat: -1
  textureSettings:
    filterMode: 1
    aniso: 0
    mipBias: 0
    wrapU: 1
    wrapV: 1
    wrapW: 1
  compressionQuality: 50
  crunchedCompression: 0
  allowsAlphaSplitting: 0
  overridden: 0
  ignorePlatformSupport: 0
  maxTextureSizeSet: 0
  compressionQualitySet: 0
  textureFormatSet: 0
- serializedVersion: 3
  buildTarget: Standalone
  maxTextureSize: 2048
  resizeAlgorithm: 0
  textureFormat: -1
  textureSettings:
    filterMode: 1
    aniso: 0
    mipBias: 0
    wrapU: 1
    wrapV: 1
    wrapW: 1
  compressionQuality: 50
  crunchedCompression: 0
  allowsAlphaSplitting: 0
  overridden: 0
  ignorePlatformSupport: 0
  maxTextureSizeSet: 0
  compressionQualitySet: 0
  textureFormatSet: 0
spriteSheet:
  serializedVersion: 2
  sprites:
  - name: __SPRITE_NAME__
    rect: {x: 0, y: 0, width: 0, height: 0}
    pivot: {x: 0.5, y: 0.5}
    border: {x: 0, y: 0, z: 0, w: 0}
    generated: 0
    outline: []
    customData: 
    physicsShape: []
    bones: []
    spriteID: 00000000000000000000000000000000
    internalID: 0
    vertices: []
    indices: 
    edges: []
    weights: []
  outline: []
  customData: 
  physicsShape: []
  bones: []
  spriteID: 00000000000000000000000000000000
  internalID: 0
  vertices: []
  indices: 
  edges: []
  weights: []
  name: __SPRITE_NAME__
  texture: __GUID__
'''

    for root, dirs, files in os.walk(OUTPUT_DIR):
        for file in files:
            if file.endswith('.png'):
                file_path = os.path.join(root, file)
                meta_path = file_path + '.meta'
                
                sprite_name = os.path.splitext(file)[0]
                guid = str(uuid.uuid4()).replace('-', '')[:32]
                
                content = meta_template.replace('__GUID__', guid).replace('__SPRITE_NAME__', sprite_name)
                
                with open(meta_path, 'w') as f:
                    f.write(content)
    
    print(f"Created meta files for all PNG textures")

def create_unity_package_manifest():
    """创建 Unity 包清单"""
    manifest = {
        "name": "com.foresttwin.ui-assets",
        "version": "1.0.0",
        "displayName": "Forest Twin UI Assets",
        "description": "森林数字孪生系统 UI 素材包 - 科技风格 UI 组件",
        "unity": "2022.1",
        "keywords": ["ui", "forest", "digital-twin", "sci-fi"],
        "author": {
            "name": "Forest Twin System"
        }
    }
    
    manifest_path = os.path.join(OUTPUT_DIR, "package.json")
    with open(manifest_path, 'w') as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    
    print(f"Created package.json")

if __name__ == "__main__":
    create_unity_meta()
    create_unity_package_manifest()
    print("Unity configuration files created!")
