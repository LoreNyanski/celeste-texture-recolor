import os
import shutil
from pathlib import Path
from tkinter import Image
from common import Color, ColorMap
from image import map_image

def map_all(dir: Path, mapping: ColorMap):
    for dirpath, dirnames, filenames in os.walk(dir):
        for filename in filenames:
            if not filename.lower().endswith(".png"):
                continue
                
            img = Image.open(Path(dirpath) / filename)
            map_image(img, mapping)
            img.save()

def name_me(src_dir: Path, out_dir: Path, mapping: ColorMap):
    shutil.copytree(src_dir, out_dir, dirs_exist_ok=True)
    map_all(out_dir, mapping)
    