import time
from image import get_all_colors, get_all_colors_in_dir, greedy_shitfuck
from pathlib import Path
from PIL import Image
import re

if __name__ == "__main__":
    print("you probably meant to run window.py instead")
    now = time.time()

# -----------  LORE'S PLAYGROUND -----------------

    test = Path(r"assets\vanillaplus_047dc")
    colors = get_all_colors_in_dir(test)
    print(greedy_shitfuck(colors, test))

    # test = Path(r"assets\test\Graphics\Atlases\Gameplay\characters\player_badeline\fallPose03.png")
    # with Image.open(test) as img:
    #     colors = get_all_colors(img)
    #     print(colors)
    
# ----------- HENRY'S PLAYGROUND -----------------


    print(f"Done in {time.time() - now} seconds")