import json
from pathlib import Path
from shutil import copytree, rmtree

from common import ColorMap, GroupConfig, ModConfig, SkinConfig, hex_to_color
from hair_config import change_all_hair_config
from mapping import map_all_images
from validation import validate_mod_config, validate_template

PROJECT_DIR = Path(__file__).parent.parent

TEMPLATE_DIR = PROJECT_DIR / "template"
OUT_DIR = PROJECT_DIR / "out"
MOD_CONFIG_DIR = PROJECT_DIR / "mod_configs"
TEMP_DIR = PROJECT_DIR / ".temp"

TEMPLATE_ENGLISH_TXT_PATH = TEMPLATE_DIR / "Dialog" / "English.txt"
TEMPLATE_GRAPHICS_DIR = TEMPLATE_DIR / "Graphics"
TEMPLATE_SPRITES_XML_PATH = TEMPLATE_DIR / "Graphics" / "Sprites.xml"
TEMPLATE_EVEREST_YAML_PATH = TEMPLATE_DIR / "everest.yaml"
TEMPLATE_SKIN_MOD_HELPER_CONFIG_PATH = TEMPLATE_DIR / "SkinModHelperConfig.yaml"
TEMPLATE_PALETTE_JSON = TEMPLATE_DIR / "template_palette.json"

def create_english_txt(out_dir: Path, mod: ModConfig):
    '''
Creates an English.txt file in out_dir/Dialog based on the mod given.

English.txt contains all the skin's display names.
    '''
    template = TEMPLATE_ENGLISH_TXT_PATH.read_text(encoding="utf-8")
    group_template, skin_template = template.split("\n")

    lines = []
    for group in mod["groups"]:
        lines.append(group_template.format(group_name = group["group_name"], group_display = group["group_display"]))
        for skin in group["skins"]:
            lines.append(skin_template.format(group_name = group["group_name"], skin_name = skin["skin_name"], skin_display = skin["skin_display"]))
    out = "\n".join(lines)

    out_path = out_dir / "Dialog" / "English.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(out, encoding="utf-8")


def copy_and_rename(src_dir: Path, out_dir: Path, mapping: dict[str, str]):
    '''
Recursively copies the contents of the src_dir to out_dir, while replacing every key
with its value in mappings.
    '''
    out_dir.mkdir(exist_ok=True)
    for filepath in src_dir.iterdir():
        name = filepath.name
        for key, value in mapping.items(): name = name.replace(key, value)
        if filepath.is_dir(): copy_and_rename(filepath, out_dir / name, mapping)
        else: filepath.copy(out_dir / name)

def change_all_sprites_xml(dir: Path, group: GroupConfig, skin: SkinConfig):
    for root, dir_names, file_names in dir.walk():
        for file_name in file_names:
            if not file_name == "Sprites.xml": continue
            file_path = root / file_name
            sprites_template = file_path.read_text("utf-8")
            out = sprites_template.format(skin_name = skin["skin_name"], group_name = group["group_name"])
            file_path.write_text(out, encoding="utf-8")
        

def create_skins(out_dir: Path, mod: ModConfig):
    '''
Copies the contents of the template Graphics folder to out_dir/Graphics, then does the following:
- substitutes all folder names.
- in each Sprites.xml, substitutes names.
- in each HairConfig.yaml substitutes the hair colors.
- recolors each sprite according to the palette.
    '''    
    # get relevant stuff from template
    template_txt = TEMPLATE_PALETTE_JSON.read_text(encoding="utf-8")
    template = validate_template(json.loads(template_txt))

    for group in mod["groups"]:
        for skin in group["skins"]:

            # create the colormap
            palette = skin["palette"]
            color_map: ColorMap = {hex_to_color(key) : hex_to_color(palette[body_part])
                                for key, body_part in template.items()}
            
            # copy the template to temp
            if TEMP_DIR.exists(): rmtree(TEMP_DIR)
            name_map = {
                "{skin_name}" : skin["skin_name"],
                "{group_name}" : group["group_name"]
            }
            copy_and_rename(TEMPLATE_GRAPHICS_DIR, TEMP_DIR, name_map)

            # do modifications
            (TEMP_DIR / "Sprites.xml").unlink(missing_ok=True)
            map_all_images(TEMP_DIR, color_map)
            change_all_hair_config(TEMP_DIR, palette)
            change_all_sprites_xml(TEMP_DIR, group, skin)

            # copy temp to the out folder
            out_path = out_dir / "Graphics"
            copytree(TEMP_DIR, out_path, dirs_exist_ok=True)
            rmtree(TEMP_DIR)

def create_sprites_xml(out_dir: Path, mod: ModConfig):
    '''
Creates a Sprites.xml file in out_dir/Graphics based on the mod given.

Sprites.xml contains the animation settings for every skin in the mod.
    '''
    template = TEMPLATE_SPRITES_XML_PATH.read_text(encoding="utf-8")
    beginning, rest = template.split("</_base_settings>")
    beginning = beginning + "</_base_settings>"
    skin_template, end = rest.split("</{group_name}_{skin_name}_no_backpack>")
    skin_template = skin_template + "</{group_name}_{skin_name}_no_backpack>"

    sections = []
    for group in mod["groups"]:
        for skin in group["skins"]:
            sections.append(skin_template.format(skin_name = skin["skin_name"], group_name = group["group_name"]))
    out = beginning + "\n\n".join(sections) + end

    out_path = out_dir / "Graphics" / "Sprites.xml"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(out, encoding="utf-8")

def create_everest_yaml(out_dir: Path, mod: ModConfig):
    '''
Creates an everest.yaml file in out_dir based on the mod given.

everest.yaml contatins the dependencies and display name of the mod.
    '''
    template = TEMPLATE_EVEREST_YAML_PATH.read_text(encoding="utf-8")

    out = template.format(mod_name = mod["mod_name"])

    out_path = out_dir / "everest.yaml"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(out, encoding="utf-8")

def create_skin_mod_helper_config_yaml(out_dir: Path, mod: ModConfig):
    '''
Creates a SkinModHelperConfig.yaml file in out_dir based on the mod given.

SkinModHelperConfig contains the skinmodhelperplus specific settings like
the location of the skin's sprites, which group a skin belongs in etc.
    '''
    template = TEMPLATE_SKIN_MOD_HELPER_CONFIG_PATH.read_text(encoding="utf-8")

    sections = []
    for group in mod["groups"]:
        for skin in group["skins"]:
            sections.append(template.format(skin_name = skin["skin_name"], group_name = group["group_name"]))
    out = "\n\n".join(sections)

    out_path = out_dir / "SkinModHelperConfig.yaml"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(out, encoding="utf-8")



def run(out_dir: Path, mod: ModConfig):
    '''
Creates the entire mod folder in out_dir based on the mod given.

This folder can be then copied into the celeste mod folder and ran 1 to 1.
    '''
    mod_dir = out_dir / mod["mod_name"]
    if mod_dir.exists(): rmtree(mod_dir)
    mod_dir.mkdir(parents=True, exist_ok=True)

    create_english_txt(mod_dir, mod)
    create_skins(mod_dir, mod)
    create_sprites_xml(mod_dir, mod)
    create_everest_yaml(mod_dir, mod)
    create_skin_mod_helper_config_yaml(mod_dir, mod)

# TODO: replace this with proper run parameters
if __name__ == "__main__":
    MOD_CONFIG_NAME = "FRG_Valentines.json"
    MOD_CONFIG_PATH = MOD_CONFIG_DIR / MOD_CONFIG_NAME
    
    dic = json.loads(MOD_CONFIG_PATH.read_text(encoding="utf-8"))
    mod = validate_mod_config(dic)

    run(OUT_DIR, mod)