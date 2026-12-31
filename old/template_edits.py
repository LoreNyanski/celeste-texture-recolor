from pathlib import Path
import os
from common import GroupConfig, Palette, SkinConfig

def change_hair_config(text: str, mapping: Palette) -> str:
    '''returns a modified version of the HairConfig.yaml rawtext according to the mapping'''
    text = text.replace("{0DHAIR0}", mapping["0DHAIR0"][0:6])
    text = text.replace("{1DHAIR0}", mapping["1DHAIR0"][0:6])
    text = text.replace("{2DHAIR0}", mapping["2DHAIR0"][0:6])
    return text

def change_all_hair_config(dir: Path, mapping: Palette):
    '''in place finds and modifies the HairConfig.yaml file in the dir'''
    for dirpath, dirnames, filenames in os.walk(dir):
        for filename in filenames:
            if not filename.lower() == "hairconfig.yaml": continue

            path = Path(dirpath) / filename
            text = path.read_text(encoding="utf-8")
            text = change_hair_config(text, mapping)
            path.write_text(text, encoding="utf-8")
            print(f"Changed: {path}")


# TODO refactor moroe stuff from export.py to here

def change_all_sprites_xml(dir: Path, group: GroupConfig, skin: SkinConfig):
    for root, dir_names, file_names in dir.walk():
        for file_name in file_names:
            if not file_name == "Sprites.xml": continue
            file_path = root / file_name
            sprites_template = file_path.read_text("utf-8")
            out = sprites_template.format(skin_name = skin["skin_name"], group_name = group["group_name"])
            file_path.write_text(out, encoding="utf-8")