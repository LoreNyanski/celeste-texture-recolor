from PIL import Image, ImageTk
import os

def overlay(lower, higher):
    result = lower.copy()
    l_pixels = lower.load()
    h_pixels = higher.load()
    r_pixels = result.load()

    width, height = result.size
    for y in range(height):
        for x in range(width):
            _,_,_,a = h_pixels[x, y]
            if a == 0:
                r_pixels[x, y] = l_pixels[x, y]
            else:
                r_pixels[x, y] = h_pixels[x, y]

    return result

def overlay_entire_fucking_spritesheet(lower_dir, higher_dir, out_dir):

    for dirpath, dirnames, filenames in os.walk(lower_dir):
        for filename in filenames:
            if not filename.lower().endswith(".png"): continue

            # yep. I'm not happy about it either
            path = os.path.join(dirpath[len(lower_dir) + 1:], filename)

            l_path = os.path.join(lower_dir, path)
            h_path = os.path.join(higher_dir, path)
            r_path = os.path.join(out_dir, path)

            l = Image.open(l_path)
            h = Image.open(h_path)

            if l.mode != "RGBA":
                print(f"skipping non-RGBA format {l.mode}")
                continue

            overlay(l, h).save(r_path)
