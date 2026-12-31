import json

from export import PROJECT_DIR, run
from validation import validate_mod_config

OUT_DIR = PROJECT_DIR / "out"
MOD_CONFIG_DIR = PROJECT_DIR / "mod_configs"

# TODO: replace this with proper run parameters
if __name__ == "__main__":
    MOD_CONFIG_NAME = "FRG_Valentines.json"
    MOD_CONFIG_PATH = MOD_CONFIG_DIR / MOD_CONFIG_NAME
    
    dic = json.loads(MOD_CONFIG_PATH.read_text(encoding="utf-8"))
    mod = validate_mod_config(dic)

    run(OUT_DIR, mod)