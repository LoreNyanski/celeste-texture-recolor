import os
from pathlib import Path
import shutil
import json

from PIL import Image
from typing import Tuple, Literal, Dict

type BodyPart = Literal["0DHAIR0", "0DHAIR1", "1DHAIR0", "1DHAIR1", "2DHAIR0", "2DHAIR1", "FACE0", "FACE1", "FACE2", "JACKET0", "JACKET1", "HANDS0", "HANDS1", "PANTS0", "PANTS1", "PANTS2", "SHOE0", "BACKPACK0", "BACKPACK1", "BOTTLE0", "BOTTLE1"]
type Color = Tuple[int, int, int, int]
type Hex = str
type Palette = Dict[BodyPart, Hex]
type Template = Dict[Hex, BodyPart]

def color_to_hex(color: Color) -> Hex:
    return "{:02X}{:02X}{:02X}{:02X}".format(*color)

def hex_to_color(hex: Hex) -> Color:
    hex = f"{hex:F<8}"[0:8] # make sure its len 8. Pad out, then cut down
    return tuple(int(hex[i:i+2], 16) for i in (0,2,4,6))

def calc_hair_secondary(hair_hex: Hex = None, hair_color: Color = None) -> Hex:
    if hair_hex: hair_color = hex_to_color(hair_hex)
    if not hair_color:
        print("guh") # shitting yourself
        return
    
    mult = 0.5255 # int("86", 16) / int("FF", 16)
    r = int(hair_color[0] * mult) 
    g = int(hair_color[1] * mult)
    b = int(hair_color[2] * mult)
    a = hair_color[3]
    return color_to_hex((r, g, b, a))

def map_image(img: Image.Image, template: Template, mapping: Palette) -> Image.Image:
    '''returns a modified version of a template image according to the mapping'''
    # 1. Get pixels
    new_img = img.copy()
    pixels = new_img.load()

    # 2. Modify the pixels
    for y in range(new_img.height):
        for x in range(new_img.width):
            current_pixel_color = pixels[x, y]
            current_pixel_hex = color_to_hex(current_pixel_color)

            # 2.1 get the body type associated with the pixel (skip pixel if none)
            if current_pixel_hex not in template: continue
            body_type = template[current_pixel_hex]

            # 2.2 recolor the pixel to the new color according to mapping
            if body_type.endswith("HAIR1"): 
                pixels[x, y] = hex_to_color(calc_hair_secondary(mapping[body_type.replace("HAIR1", "HAIR0")]))
            else: 
                pixels[x, y] = hex_to_color(mapping[body_type])

    # 3. return new img
    return new_img

def map_all_images(dir: Path, template: Template, mapping: Palette):
    '''in place modifies all template images according to the mapping'''
    for dirpath, dirnames, filenames in os.walk(dir):
        for filename in filenames:
            if not filename.lower().endswith(".png"):
                continue
                
            path = Path(dirpath) / filename
            img = Image.open(path)
            img = map_image(img, template, mapping)
            img.save(path)
            print(f"Mapped: {path}")

def change_hair_config(text: str, mapping: Palette) -> str:
    '''returns a modified version of the HairConfig.yaml rawtext according to the mapping'''
    text = text.replace("44B7FF", mapping["0DHAIR0"][0:6])
    text = text.replace("AC3232", mapping["1DHAIR0"][0:6])
    text = text.replace("FF6DEF", mapping["2DHAIR0"][0:6])
    return text

def change_all_hair_config(dir: Path, mapping: Palette):
    '''in place finds and modifies the HairConfig.yaml file in the dir'''
    for dirpath, dirnames, filenames in os.walk(dir):
        for filename in filenames:
            if not filename.lower() == "hairconfig.yaml": continue

            path = Path(dirpath) / filename
            text = path.read_text()
            text = change_hair_config(text, mapping)
            path.write_text(text)
            print(f"Changed: {path}")

def create_output(src_dir: Path, out_dir: Path, template: Template, mapping: Palette):
    shutil.copytree(src_dir, out_dir, dirs_exist_ok=True)
    map_all_images(out_dir, template, mapping)
    change_all_hair_config(out_dir, mapping)

if __name__ == "__main__":
    PALETTE_NAME = "madeline"
    TEMPLATE_DIR = Path("./template/sprites/")
    TEMPLATE_MAP_PATH = Path("./template/body_parts.json")
    PALETTE_PATH = Path(f"./palettes/{PALETTE_NAME}.json")
    OUT_DIR = Path(f"./out/{PALETTE_NAME}/")

    with open(TEMPLATE_MAP_PATH) as f:
        template: Template = json.load(f)
    with open(PALETTE_PATH) as f:
        mapping: Palette = json.load(f)

    create_output(TEMPLATE_DIR, OUT_DIR, template, mapping)
