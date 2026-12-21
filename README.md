# celeste-texture-recolor
what no bitches on valentines day does to a mf (we are alone)

## Adding the mod to Celeste

1. Copy the entire FRG_Valentines folder to Steam\steamapps\common\Celeste\Mods
2. Launch through Everest (or Olympus or whatever its called)

It should automatically download dependencies


## Adding a new player skin

1. In Graphics\Atlases\Gameplay:
    - Find all folders called default and default_no_backpack and create copies of them. 
    - Rename the folders to the skin's name (default -> {name} | default_no_backpack -> {name}_no_backpack).
2. In Graphics\FRG: 
    - Create copies of the default and default_no_backpack folders.
    - Rename these folders like last time.
    - Inside both folders, open the Sprites.xml and replace all instances of default with {name}.
3. In SkinModeHelperConfig.yaml:
    - Copy and paste the 2 default groups to the end of the file.
    - Replace all instances of default with {name} in the freshly pasted groups.
    - Make sure to set the "Player_List" variable to true. Otherwise your skin wont show up in game.
4. In Dialog\English.txt:
    - Copy and paste the default line to the end of the file.
    - Replace both instances of default with {name} in the freshly pasted line.
5. In Graphics\Sprites.xml:
    - Copy and paste the 2 divs called FRG_default and FRG_default_no_backpack to just before </Sprites>.
    - Replace all instances of default with {name} in the freshly pasted divs.

Now the skin should be selectable in game through Skin Mod Helper under the category FRG as {name}.
All that is left is to replace every single sprite in the Atlases\Gameplay folder with your new character's sprites.

## Using the recolor tool

WIP
