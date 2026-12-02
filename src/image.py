from pathlib import Path
from PIL.Image import Image as Im
from PIL import Image
from common import ColorMap, Color
from typing import Tuple, List, Dict, cast
from collections import defaultdict
import os


def map_image(img: Im, mapping: ColorMap) -> None:
    new_img = img.copy()
    pixels = new_img.load()

    # 2. Modify the pixels on the new copy
    for y in range(new_img.height):
        for x in range(new_img.width):
            current_pixel = pixels[x, y]
            if current_pixel in mapping:
                pixels[x, y] = mapping[current_pixel]

    # 3. Return the new image
    return new_img


def get_all_colors(img: Im) -> list[Color]:
    """
    Returns a list of all the colors (RGBA) in an image. Most common colors first.
    """
    colors_counts = img.getcolors()
    colors_counts.sort(key=lambda x: x[0], reverse=True)
    colors = [colors for count, colors in colors_counts]
    if (0,0,0,0) in colors: colors.remove((0,0,0,0))
    return colors

def get_all_colors_in_dir(dir: Path) -> list[Color]:
    color_counts = defaultdict(int)

    for dirpath, dirnames, filenames in os.walk(dir):
        for filename in filenames:
            if not filename.lower().endswith(".png"): continue
                   
            with Image.open(Path(dirpath) / filename) as im:
                im_counts = im.getcolors()
                for count, color in im_counts:
                    color_counts[color] += count

    color_counts = sorted(color_counts.items(), key=lambda x: x[1], reverse=True)
    colors = [color for color, count in color_counts]
    if (0,0,0,0) in colors: colors.remove((0,0,0,0))
    return colors


def greedy_shitfuck(dir: Path) -> Tuple[List[Color], Dict[Path, Im]]:
    """
    Does everything because why the hell not. Returns a tuple that has:
    - list of all colors in the dir (most common first)
    - a mapping of Path to Image which has the smallest set of images that covers all colors
    """
    return
