from typing import get_args, Dict

from common import Hex, BodyPart, Palette, Template
from common import hex_to_color, color_to_hex

def calc_hair_secondary(hair_hex: Hex) -> Hex:
    hair_color = hex_to_color(hair_hex)
    
    mult = 0.5255 # int("86", 16) / int("FF", 16)
    r = int(hair_color[0] * mult) 
    g = int(hair_color[1] * mult)
    b = int(hair_color[2] * mult)
    a = hair_color[3]

    return color_to_hex((r, g, b, a))

def validate_hex(string: str) -> Hex:
    '''makes sure the string is exactly length 8, uppercase and only has base16 digits'''
    if not (len(string) == 6 or len(string) == 8): raise ValueError("bad length hex code grrrr")
    hex = f"{string:F<8}".upper()
    if not set(hex) <= set("0123456789ABCDEF"): raise ValueError("bad hex code grrrr")
    return hex

def validate_body_part(string: str) -> BodyPart:
    '''makes sure the string uppercase and is a valid body part'''
    body_part = string.upper()
    if not body_part in get_args(BodyPart.__value__): raise ValueError("bad body part grrrr")
    return body_part

def validate_hair_secondaries(palette: Palette) -> Palette:
    '''makes sure the palette has the correct secondary hair colors'''
    for bp, h in palette.items():
        if bp.endswith("HAIR1"):
            hair0_h = palette[bp.replace("HAIR1", "HAIR0")]
            new_h = calc_hair_secondary(hair0_h)
            if not h == new_h: 
                print(f"Warning: overwrote the color for {bp} to match the automatically generated secondary hair color")
                palette[bp] = new_h
    return palette

def validate_palette(dictionary: Dict) -> Palette:
    '''makes sure the dictionary is a valid body part to hex mapping'''
    return {validate_body_part(bp) : validate_hex(h) for bp, h in dictionary.items()}

def validate_template(dictionary: Dict) -> Template:
    '''makes sure the dictionary is a valid hex to body part mapping'''
    return {validate_hex(h) : validate_body_part(bp) for h, bp in dictionary.items()}