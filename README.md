# celeste-texture-recolor
what no bitches on valentines day does to a mf (we are alone)

## Adding the mod to Celeste

1. Copy the entire FRG_Valentines folder to Steam\steamapps\common\Celeste\Mods
2. Launch through Everest (or Olympus or whatever its called)

It should automatically download dependencies


## Adding a new player skin

1. In Graphics\Atlases\Gameplay:
    - Find all folders called default and default_no_backpack and create copies of them. 
    - Rename the folders to the skin's name (default -> {name} | default_no_backpack -> {name}_no_backpack)
2. In Graphics\FRG: 
    - Create copies of the default and default_no_backpack folders.
    - Rename these folders like last time.
    - Inside both folders, open the Sprites.xml and replace all instances of default with {name}
3. In SkinModeHelperConfig.yaml:
    - Copy the default groups and paste to the end of the file.
    - Replace all instances of default in the freshly pasted groups with {name}
4. In Dialog\English.txt:
    - Copy the default line and past to the end of the file.
    - Replace default with {name} in this line
5. In Graphics\Sprites.xml:
    - Copy the 2 divs called FRG_default and FRG_default_no_backpack and paste.
    - Replace all instances of default in the freshly pasted divs with {name}

Now the skin should be selectable in game through Skin Mod Helper under the category FRG under as {name}.
All that is left is to replace every single sprite in the Atlases\Gameplay folder with your new character's sprites.

## Using the recolor tool

WIP
