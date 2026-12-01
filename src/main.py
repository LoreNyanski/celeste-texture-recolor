import time
from image import get_all_colors
from pathlib import Path
from PIL import Image

if __name__ == "__main__":
    print("you probably meant to run window.py instead")
    now = time.time()

    test = Path(r"assets\test\Graphics\Atlases\Gameplay\characters\player_badeline\fallPose03.png")
    with Image.open(test) as img:
        colors = get_all_colors(img)
        print(colors)

    print(f"Done in {time.time() - now} seconds")