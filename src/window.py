from collections.abc import Callable
import json
from pathlib import Path
from typing import List
import tkinter as tk
from PIL import Image, ImageTk

from main import TEMPLATE_PALETTE_JSON, TEMPLATE_GRAPHICS_DIR
from recolor import recolor_image
from common import ColorMap, Palette, Template, color_to_hex, hex_to_color, get_contrasting_color
from validation import validate_hex, validate_template

def display_mapping(root, color_map: ColorMap, on_map_change: Callable[[], None] = None) -> None:
    """
    Creates 
    Modifies `color_map` by reference on user change.
    """

    for i, key in enumerate(color_map.keys()):
        entry_value = tk.StringVar()

        label = tk.Label(root, text="#" + color_to_hex(key))
        entry = tk.Entry(root, textvariable=entry_value, validate="focusout")

        def on_change(value=entry_value, key=key, entry=entry):
            try:
                hex = validate_hex(value.get())
            except ValueError:
                return True

            color = hex_to_color(hex)

            color_map[key] = color
            entry.configure(
                background="#" + color_to_hex(color_map[key])[0:6], 
                foreground="#" + color_to_hex(get_contrasting_color(color_map[key]))[0:6]
            )

            if on_map_change is not None: on_map_change()
            return True

        label.configure(
            background="#" + color_to_hex(key)[0:6], 
            foreground="#" + color_to_hex(get_contrasting_color(key))[0:6]
        )
        entry.configure(
            background="#" + color_to_hex(color_map[key])[0:6], 
            foreground="#" + color_to_hex(get_contrasting_color(color_map[key]))[0:6], 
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

        label = get_tk_image_label(root, int_upscale(recolor_image(image, color_map), scale))
        label.grid(row=i, column=1)

def color_map_to_palette(color_map: ColorMap, template: Template) -> Palette:
    return {template[color_to_hex(key)] : color_to_hex(value) for key, value in color_map.items()}

def save_palette(palette: Palette, out_dir: str, name: str):
    path = Path(out_dir) / f"{name}.json"
    with open(path, "w") as f:
        json.dump(palette, f, indent=4)

if __name__ == "__main__":
    root = tk.Tk()
    root.title("My App")
    root.geometry("800x600")

    template_txt = TEMPLATE_PALETTE_JSON.read_text(encoding="utf-8")
    template = validate_template(json.loads(template_txt))
    color_map_ref: ColorMap = {hex_to_color(key) : hex_to_color(key) for key in template.keys()}

    img_dir = TEMPLATE_GRAPHICS_DIR / "Atlases" / "Gameplay" / "characters" / "{group_name}" / "{skin_name}"
    imgs = [
        Image.open(img_dir / "idle00.png"),
        Image.open(img_dir / "jumpFast00.png"),
        Image.open(img_dir / "launchRecover06.png"),
        Image.open(img_dir / "spin12.png"),
        Image.open(img_dir / "walk_carry_theo07.png")
    ]

    container = tk.Frame(root)
    container.pack(fill=tk.BOTH, expand=True)

    # 2. Create the Left and Right frames inside the container
    left_frame = tk.Frame(container, bg="lightblue")
    left_frame.grid(row=0, column=0)

    right_frame = tk.Frame(container, bg="lightgreen")
    right_frame.grid(row=0, column=1)

    def a():
        display_images(right_frame, imgs, color_map_ref)

    a()    
    display_mapping(left_frame, color_map_ref, a)
    
    root.mainloop()
    print(color_map_ref)
    save_palette(color_map_to_palette(color_map_ref, template), "./palettes/", "rename_me")


# {(4, 0, 0, 255): (4, 0, 0, 255), (172, 50, 50, 255): (212, 190, 175), (69, 40, 60, 255): (34, 29, 39), (135, 55, 36, 255): (37, 36, 47), (63, 63, 116, 255): (15, 30, 64), (91, 110, 225, 255): (53, 89, 143), (104, 161, 0, 255): (216, 169, 153), (90, 26, 26, 255): (147, 122, 102), (255, 255, 255, 255): (255, 255, 255, 255), (149, 191, 71, 255): (230, 189, 182), (215, 123, 186, 255): (215, 123, 186, 255)}