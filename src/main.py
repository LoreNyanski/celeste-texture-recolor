from pathlib import Path
import shutil
import json
from common import hex_to_color
from common import Template, Palette, ColorMap
from mapping import map_all_images
from hair_config import change_all_hair_config
from validation import validate_palette, validate_template, validate_hair_secondaries

PALETTE_NAME = "rename_me"
SPRITES_DIR = Path("./template/sprites/")
TEMPLATE_PATH = Path("./template/body_parts.json")
PALETTE_PATH = Path(f"./palettes/{PALETTE_NAME}.json")
OUT_DIR = Path(f"./out/{PALETTE_NAME}/")

def run(src_dir: Path, out_dir: Path, template: Template, palette: Palette):
    mapping: ColorMap = {hex_to_color(key) : hex_to_color(palette[body_part])
                        for key, body_part in template.items()}
    shutil.copytree(src_dir, out_dir, dirs_exist_ok=True)
    map_all_images(out_dir, mapping)
    change_all_hair_config(out_dir, palette)

def read_template(template_path: Path) -> Template:
    with open(template_path) as f:
        template = validate_template(json.load(f))
    return template

def read_palette(palette_path: Path) -> Palette:
    with open(palette_path) as f:
        palette = validate_palette(json.load(f))
        palette = validate_hair_secondaries(palette)
    return palette

if __name__ == "__main__":
    template = read_template(TEMPLATE_PATH)
    palette = read_palette(PALETTE_PATH)

    run(SPRITES_DIR, OUT_DIR, template, palette)