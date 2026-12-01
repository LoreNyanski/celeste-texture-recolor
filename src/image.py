from PIL.Image import Image
from common import ColorMap, Color


def map_image(img: Image, mapping: ColorMap) -> None:
    """
    Maps image in palce
    """
    pixels = img.load()

    for y in range(img.height):
        for x in range(img.width):
            pixels[x, y] = mapping[pixels[x, y] if pixels[x, y] in mapping else pixels[x, y]]


def get_all_colors(img: Image) -> list[Color]:
    # img.convert("RGBA")
    colors_counts = img.getcolors()
    colors = [colors for count, colors in colors_counts]
    return colors

# def color_to_hex(color: Color) -> str: