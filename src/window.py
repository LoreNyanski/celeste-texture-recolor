from collections.abc import Callable
import tkinter as tk
from PIL import Image, ImageTk
from common import ColorMap
from image import get_all_colors, map_image
import re

root = tk.Tk()
root.title("My App")
root.geometry("300x200")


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


def display_images(root, image: Image.Image, color_map: ColorMap):
    scale = 2

    image = image.resize((image.width * scale, image.height * scale), Image.Resampling.NEAREST)
    img = ImageTk.PhotoImage(image)
    label = tk.Label(root, image=img)
    label.image = img #you have to set image here as well other wise the garbage collector fucks you
    
    label.grid(row=0, column=0)

    image = image.resize((image.width * scale, image.height * scale), Image.Resampling.NEAREST)
    image = map_image(image, color_map)

    img = ImageTk.PhotoImage(image)
    label = tk.Label(root, image=img)
    label.image = img #you have to set image here as well other wise the garbage collector fucks you
    
    label.grid(row=0, column=1)


if __name__ == "__main__":
    dict_ref = {}
    img = Image.open("./assets/vanillaplus_047dc/Graphics/Atlases/Gameplay/cutscenes/payphone/badeline04.png")
    colors = get_all_colors(img)

    for k in colors:
        dict_ref[k] = k

    container = tk.Frame(root)
    container.pack(fill=tk.BOTH, expand=True)

    # 2. Create the Left and Right frames inside the container
    left_frame = tk.Frame(container, bg="lightblue")
    left_frame.grid(row=0, column=0)

    right_frame = tk.Frame(container, bg="lightgreen")
    right_frame.grid(row=0, column=1)

    def a():
        display_images(right_frame, img, dict_ref)

    a()    
    display_mapping(left_frame, dict_ref, a)
    

    root.mainloop()
