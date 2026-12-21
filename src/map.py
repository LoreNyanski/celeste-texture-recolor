import os
import shutil
from pathlib import Path
from PIL import Image
from common import Color, ColorMap
from image import map_image

def map_all(dir: Path, mapping: ColorMap):
    for dirpath, dirnames, filenames in os.walk(dir):
        for filename in filenames:
            if not filename.lower().endswith(".png"):
                continue
                
            path = Path(dirpath) / filename
            img = Image.open(path)
            img = map_image(img, mapping)
            img.save(path)

def name_me(src_dir: Path, out_dir: Path, mapping: ColorMap):
    shutil.copytree(src_dir, out_dir, dirs_exist_ok=True)
    map_all(out_dir, mapping)
    