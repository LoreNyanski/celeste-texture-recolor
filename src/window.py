from collections.abc import Callable
from pathlib import Path
from typing import List
import tkinter as tk
from PIL import Image, ImageTk
from common import ColorMap
from image import get_all_colors, map_image, get_all_colors_in_dir, greedy_shitfuck
import re


def color_to_hex(color):
    return '#{:02x}{:02x}{:02x}'.format(*color)

def hex_to_color(hex: str):
    if re.search("[0-9ABCDEFabcdef]{6}", hex) == None:
        return None
    a = [int(hex[2 * i:2 * i + 2], 16) for i in range(len(hex) // 2)]
    return (a[0], a[1], a[2])

def get_contrasting_color(color):
    lum = (color[0] + color[1] + color[2]) / 255 / 3
    lum = 255 if lum < 0.5 else 0
    return (lum, lum, lum)


def display_mapping(root, color_map: ColorMap, on_map_change: Callable[[ColorMap], None] = None) -> None:
    """
    Creates 
    Modifies `color_map` by reference on user change.
    """

    for i, key in enumerate(color_map.keys()):
        entry_value = tk.StringVar()

        label = tk.Label(root, text=color_to_hex(key))
        entry = tk.Entry(root, textvariable=entry_value, validate="focusout")

        def on_change(value=entry_value, key=key, entry=entry):
            color = hex_to_color(value.get())

            if color is None:
                return True

            color_map[key] = color
            entry.configure(
                background=color_to_hex(color_map[key]), 
                foreground=color_to_hex(get_contrasting_color(color_map[key]))
            )

            if on_map_change is not None: on_map_change()
            return True

        label.configure(
            background=color_to_hex(key), 
            foreground=color_to_hex(get_contrasting_color(key))
        )
        entry.configure(
            background=color_to_hex(color_map[key]), 
            foreground=color_to_hex(get_contrasting_color(color_map[key])), 
            validatecommand=on_change
        )

        label.config(font = ("Courier New", 14))
        entry.config(font = ("Courier New", 14))

        label.grid(row=i, column=0)
        entry.grid(row=i, column=1)


def get_tk_image_label(root, image: Image.Image):
    tk_img = ImageTk.PhotoImage(image)
    label = tk.Label(root, image=tk_img)
    label.image = tk_img
    return label


def int_upscale(image: Image.Image, factor: int = 1):
    return image.resize((image.width * factor, image.height * factor), Image.Resampling.NEAREST)


def display_images(root, images: List[Image.Image], color_map: ColorMap):
    scale = 5

    for i, image in enumerate(images):
        label = get_tk_image_label(root, int_upscale(image, scale))
        label.grid(row=i, column=0)

        label = get_tk_image_label(root, int_upscale(map_image(image, color_map), scale))
        label.grid(row=i, column=1)


if __name__ == "__main__":
    root = tk.Tk()
    root.title("My App")
    root.geometry("800x600")

    # imgs = [
    #     # Image.open(r"assets\frogeline_skinpack\Graphics\Atlases\Gameplay\characters\player_no_backpack\climb12.png"),
    #     # Image.open(r"C:\Users\20241427\Documents\Celeste\celeste-texture-recolor\assets\frogeline_skinpack\Graphics\Atlases\Gameplay\characters\player_no_backpack\sitDown00.png"),
    #     # Image.open(r"assets\vanillaplus_047dc\Graphics\Atlases\Gameplay\characters\player_no_backpack\death_h04.png")
    # ]
    dict_ref = {}
    colors = get_all_colors_in_dir(Path(r".\assets\hank\Graphics\Atlases\Gameplay\characters\Hank\Hank"))
    for color in colors:
        dict_ref[color] = color

    shitfuck = greedy_shitfuck(colors, Path(r".\assets\hank\Graphics\Atlases\Gameplay\characters\Hank\Hank"))

    print(colors)
    print(shitfuck)

    if len(colors) == 0:
        exit("fuck")

    container = tk.Frame(root)
    container.pack(fill=tk.BOTH, expand=True)

    # 2. Create the Left and Right frames inside the container
    left_frame = tk.Frame(container, bg="lightblue")
    left_frame.grid(row=0, column=0)

    right_frame = tk.Frame(container, bg="lightgreen")
    right_frame.grid(row=0, column=1)

    def a():
        display_images(right_frame, shitfuck.values(), dict_ref)

    a()    
    display_mapping(left_frame, dict_ref, a)
    
    root.mainloop()
    print(dict_ref)


# {(4, 0, 0, 255): (4, 0, 0, 255), (172, 50, 50, 255): (212, 190, 175), (69, 40, 60, 255): (34, 29, 39), (135, 55, 36, 255): (37, 36, 47), (63, 63, 116, 255): (15, 30, 64), (91, 110, 225, 255): (53, 89, 143), (104, 161, 0, 255): (216, 169, 153), (90, 26, 26, 255): (147, 122, 102), (255, 255, 255, 255): (255, 255, 255, 255), (149, 191, 71, 255): (230, 189, 182), (215, 123, 186, 255): (215, 123, 186, 255)}