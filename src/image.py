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
                if im.mode != "RGBA": continue

                im_counts = im.getcolors()
                for count, color in im_counts:
                    color_counts[color] += count

    color_counts = sorted(color_counts.items(), key=lambda x: x[1], reverse=True)
    colors = [color for color, count in color_counts]
    if (0,0,0,0) in colors: colors.remove((0,0,0,0))
    return colors


def greedy_shitfuck(colors: List[Color], dir: Path) -> Dict[Path, Im]:
    """
    No longer does everything because fuck that. Given a list of Colors returns
    mapping of Path to Image which has the smallest set of images that covers all colors
    """
    result = {}

    while colors:
        best_path: Path = None
        best_image: Im = None
        best_relevant_colors: List[Color]
        best_num_of_colors: int = 0
        best_lowest_color_count: int = 0

        for dirpath, dirnames, filenames in os.walk(dir):
            for filename in filenames:
                if not filename.lower().endswith(".png"): continue

                path = Path(dirpath) / filename 
                with Image.open(path) as im:
                    color_counts = im.getcolors()
                    relevant_colors = [(count, color) for count, color in color_counts if color in colors]
                    if not relevant_colors: continue

                    num_of_colors = len(relevant_colors)
                    lowest_color_count = min(relevant_colors, key=lambda x: x[0])[0]
                    relevant_colors = [color for count, color in relevant_colors]
                    
                    if num_of_colors < best_num_of_colors: continue
                    if num_of_colors == best_num_of_colors and lowest_color_count <= best_lowest_color_count: continue
                    best_path = path
                    best_image = im.copy()
                    best_relevant_colors = relevant_colors
                    best_num_of_colors = num_of_colors
                    best_lowest_color_count = lowest_color_count
        if best_num_of_colors == 0: break

        result[best_path] = best_image
        colors = [color for color in colors if color not in best_relevant_colors]
        print(f"Added {best_path}")

    return result