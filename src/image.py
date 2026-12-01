from pathlib import Path
from PIL.Image import Image as Im
from PIL import Image
from common import ColorMap, Color
import os


def map_image(img: Im, mapping: ColorMap) -> None:
    """
    Maps image in palce
    """
    pixels = img.load()

    for y in range(img.height):
        for x in range(img.width):
            pixels[x, y] = mapping[pixels[x, y] if pixels[x, y] in mapping else pixels[x, y]]


def get_all_colors(img: Im) -> list[Color]:
    """
    Returns a list of all the colors (RGBA) in an image. Most common colors first.
    """
    colors_counts = img.getcolors()
    colors_counts.sort(key=lambda x: x[0], reverse=True)
    colors = [colors for count, colors in colors_counts]
    colors.remove((0,0,0,255))
    return colors

def get_all_colors_in_dir(dir: Path) -> list[Color]:

    for dirpath, dirnames, filenames in os.walk(dir):
        for filename in filenames:
            if not filename.lower().endswith(".png"):
                continue
                   
            # with Image.open(Path(dirpath) / filename) as im:
            #     im.