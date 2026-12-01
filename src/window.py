import tkinter as tk
from PIL import Image
from common import ColorMap
from image import get_all_colors


root = tk.Tk()
root.title("My App")
root.geometry("300x200")


def color_to_hex(color):
    return '#{:02x}{:02x}{:02x}'.format(*color)

def get_inverse_color(color):
    return (255 - color[0], 255 - color[1], 255 - color[2], 255 - color[3])


def display_mapping(img: Image.Image, mapping_result: ColorMap):

    for i, key in enumerate(mapping_result.keys()):
        change_var = tk.StringVar()

        label = tk.Label(root, text=color_to_hex(key))
        entry = tk.Entry(root, textvariable=change_var, validate="focusout", validatecommand=lambda x=change_var : print(x))

        label.configure(background=color_to_hex(key), foreground=color_to_hex(get_inverse_color(key)))
        entry.configure(background=color_to_hex(mapping_result[key]), foreground=color_to_hex(get_inverse_color(mapping_result[key])))

        label.grid(row=i, column=0)
        entry.grid(row=i, column=1)



if __name__ == "__main__":
    dict_ref = {}
    img = Image.open("./assets/vanillaplus_047dc/Graphics/Atlases/Gameplay/cutscenes/payphone/badeline04.png")
    colors = get_all_colors(img)

    for k in colors:
        dict_ref[k] = k

    display_mapping(img, dict_ref)

    root.mainloop()
