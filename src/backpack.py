import os
import tkinter as tk
import shutil
from PIL import Image, ImageTk
from window import get_tk_image_label, int_upscale

BACKPACK_DIR = r".\assets\Hank_yes-bag"
NO_BACKPACK_DIR = r".\assets\Hank_no-bag"
OUT_DIR = r".\assets\backpack"

OFF_BLACK = (4, 0, 0)
BAG_COLORS = [(135, 55, 36), (69, 40, 60), (103, 119, 136), (77, 92, 107), (66, 80, 95)]
CLIP_GREY = (103, 119, 136)

def get_backpack(w_backpack, wo_backpack):
    r_image = w_backpack.copy()
    width, height = w_backpack.size

    w_pixels = w_backpack.load()
    wo_pixels = wo_backpack.load()
    r_pixels = r_image.load()

    for y in range(height):
        for x in range(width):
            r, g, b, a = w_pixels[x, y]
            if (
                (r, g, b) == OFF_BLACK or 
                wo_pixels[x, y] == w_pixels[x, y] or
                (r, g, b) not in BAG_COLORS
            ):                
                r_pixels[x, y] = (0, 0, 0, 0)
                continue

            r_pixels[x, y] = w_pixels[x, y]

    flooded = [[False] * width for _ in range(height)]

    def flood_fill_mask(x, y):
        if x < 0 or x >= width: return
        if y < 0 or y >= height: return
        
        _,_,_,a = r_pixels[x, y]
        if a == 0:
            return

        if flooded[y][x]:
            return

        flooded[y][x] = True

        flood_fill_mask(x - 1, y)
        flood_fill_mask(x + 1, y)
        flood_fill_mask(x, y + 1)
        flood_fill_mask(x, y - 1)

    for y in range(height):
        for x in range(width):
            r,g,b,_ = r_pixels[x, y]
            if (r, g, b) == CLIP_GREY:
                flood_fill_mask(x, y)

    for y in range(height):
        for x in range(width):
            if not flooded[y][x]:
                r_pixels[x, y] = (0, 0, 0, 0)

    return r_image


if __name__ == "__main__":

    shutil.copytree(BACKPACK_DIR, OUT_DIR, dirs_exist_ok=True)

    for dirpath, dirnames, filenames in os.walk(BACKPACK_DIR):
        print(dirpath, filenames)
        for filename in filenames:
            if not filename.lower().endswith(".png"): continue

            # yep. I'm not happy about it either
            path = os.path.join(dirpath[len(BACKPACK_DIR) + 1:], filename)

            w_path = os.path.join(BACKPACK_DIR, path)
            wo_path = os.path.join(NO_BACKPACK_DIR, path)
            r_path = os.path.join(OUT_DIR, path)

            print(path)

            w = Image.open(w_path)

            if w.mode != "RGBA":
                print(f"skipping non-RGBA format {w.mode}")
                continue

            try:
                # sometimes the backpack sprite animations have fewer frames
                # then we fallback on the last image and hope it was good enough  
                wo = Image.open(wo_path)
            except:
                print(f"misshing {filename} sprite not found, falling back")

            if w.size != wo.size:
                print("fallback definitely failed; images are different sizes")
                w.save(r_path)
                continue

            get_backpack(w, wo).save(r_path)

    # sprites = ["Graphics\Atlases\Gameplay\characters\Hank\Hank\idle02.png"]
    # scale = 4

    # root = tk.Tk()
    # root.title("My App")
    # root.geometry(f"{len(sprites) * 38 * scale}x{3 * 60 * scale}")

    # for i, sprite in enumerate(sprites):

    #     w = os.path.join(BACKPACK_DIR, sprite)
    #     wo = os.path.join(NO_BACKPACK_DIR, sprite)

    #     w = Image.open(w)
    #     wo = Image.open(wo)

    #     b = get_backpack(w, wo)

    #     get_tk_image_label(root, int_upscale(w, scale)).grid(row=0, column=i)
    #     get_tk_image_label(root, int_upscale(wo, scale)).grid(row=1, column=i)
    #     get_tk_image_label(root, int_upscale(b, scale)).grid(row=2, column=i)

    # root.mainloop()