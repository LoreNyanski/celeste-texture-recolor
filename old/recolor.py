import os
from PIL import Image
from pathlib import Path
from common import ColorMap

def recolor_image(img: Image.Image, mapping: ColorMap) -> Image.Image:
    '''returns a modified version of a template image according to the mapping'''
    # 1. Get pixels
    new_img = img.copy()
    pixels = new_img.load()

    # 2. Modify the pixels
    for y in range(new_img.height):
        for x in range(new_img.width):
            current_pixel = pixels[x, y]
            if current_pixel in mapping: pixels[x, y] = mapping[current_pixel]

    # 3. return new img
    return new_img

def recolor_all_images(dir: Path, mapping: ColorMap) -> None:
    '''in place modifies all template images according to the mapping'''
    for dirpath, dirnames, filenames in os.walk(dir):
        for filename in filenames:
            if not filename.lower().endswith(".png"):
                continue
                
            path = Path(dirpath) / filename
            img = Image.open(path)
            img = recolor_image(img, mapping)
            img.save(path)
            print(f"Mapped: {path}")