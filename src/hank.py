from pathlib import Path
from overlay import overlay_entire_fucking_spritesheet
import shutil
import map

backpack_mapping = {
    (135, 55, 36, 255): (255, 193, 7, 255), 
    (69, 40, 60, 255): (245, 127, 23, 255), 
    (103, 119, 136, 255): (121, 85, 72, 255), 
    (66, 80, 95, 255): (78, 52, 46, 255), 
}

madeline_mapping = {
    (69, 40, 60, 255): (33, 33, 33, 255),
    (135, 55, 36, 255): (55, 71, 79, 255),
    
    
    (63, 63, 116, 255): (51, 105, 30, 255),
    (91, 110, 225, 255): (85, 139, 47, 255),
}


if __name__ == "__main__":
    shutil.copytree("./assets/backpack", "./assets/hank", dirs_exist_ok=True)

    map.map_all(Path("./assets/hank"), backpack_mapping)

    overlay_entire_fucking_spritesheet(
        './assets/Hank_yes-bag',
        './assets/hank',
        './assets/hank'
    )

    map.map_all(Path("./assets/hank"), madeline_mapping)

