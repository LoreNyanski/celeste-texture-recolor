from pathlib import Path
from typing import Literal, Tuple, Dict, TypedDict, List

type BodyPart = Literal["0DHAIR0", "0DHAIR1", "1DHAIR0", "1DHAIR1", "2DHAIR0", "2DHAIR1", "FACE0", "FACE1", "FACE2", "JACKET0", "JACKET1", "HANDS0", "HANDS1", "PANTS0", "PANTS1", "PANTS2", "SHOE0", "BACKPACK0", "BACKPACK1", "BOTTLE0", "BOTTLE1"]
type Color = Tuple[int, int, int, int]
type Hex = str
type Palette = Dict[BodyPart, Hex]
type Template = Dict[Hex, BodyPart]
type ColorMap = Dict[Color, Color]

def color_to_hex(color: Color) -> Hex:
    return "{:02X}{:02X}{:02X}{:02X}".format(*color)

def hex_to_color(hex: Hex) -> Color:
    return tuple(int(hex[i:i+2], 16) for i in (0,2,4,6))

def get_contrasting_color(color: Color) -> Color:
    lum = (color[0] + color[1] + color[2]) / 255 / 3
    lum = 255 if lum < 0.5 else 0
    return (lum, lum, lum, 255)

def copy_and_rename(src_dir: Path, out_dir: Path, mapping: dict[str, str]):
    '''
Recursively copies the entire directory tree rooted at src_dir.
Replaces all occurances of key with value in directory and file names. 
    '''
    out_dir.mkdir(exist_ok=True)
    for filepath in src_dir.iterdir():
        name = filepath.name
        for key, value in mapping.items(): name = name.replace(key, value)
        if filepath.is_dir(): copy_and_rename(filepath, out_dir / name, mapping)
        else: filepath.copy(out_dir / name)

def write_text(p: Path, txt: str):
    '''
Creates parent directories if missing then writes text to the specified path.
    '''
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(txt, encoding="utf-8")

class SkinConfig(TypedDict):
    skin_name: str
    skin_display: str
    palette: Palette

class GroupConfig(TypedDict):
    group_name: str
    group_display: str
    skins: List[SkinConfig]

class ModConfig(TypedDict):
    mod_name: str
    groups: List[GroupConfig]

