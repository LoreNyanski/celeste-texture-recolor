# celeste-texture-recolor
what no bitches on valentines day does to a mf (we are alone)

This readme will walk you through the process of making your own skinmod.

## Setting up the venv

This project uses python, thus you need to have a working python version and need to install dependencies. Make a virtual environment by running the following command

```
python -m venv .venv
```

then active it and install the dependencies using these commands

```
source .venv/bin/activate 
# or source .venv/Scripts/activate.bat on windows

pip install -r requirements.txt
```

Your venv should be sufficiently set up now. Make sure the venv is activated before running files.

## Using the recolor tool to create palettes

Run src/window.py. You will see 2 columns of colored text fields on the left (colormap), and 2 columns of sprites on the right (preview).

For every color in the left column, you can enter a new color (in hex code) in the right column. The app will recolor every single occurance of the left color in the sprites to the right color. The moment you click away from the field, it should update the active palette. This will lead to the background color of the text field changing to match your hex code and the second column of sprites will now reflect your changes.

Currently it is unecessary to put fields for the 2nd, 4th, and 6th colors as they will be recomputed at runtime anyways

Once you are satisfied with your palette, just exit the window, and you will see a rename_me.json in the palettes directory. This is the palette for the skin you just made.

If you want you can also just skip using this tool by just directly editing a json, making sure it has a color assigned for all body parts.

## Creating the mod

For now you have to manually build the ModConfig json. Use FRG_Valentines.json as an example/template and just fill in mod, group and skin names to your heart's content. Then, for each skin you want to make you must make a palette (see previous category) and put it in the skin's "palette" field.

One you are done building the ModConfig json, open main.py and on line 11 change the variable to match your new modconfig's name. (im sorry, i was too lazy to set up proper input :pensive:)

Lastly, run src/main.py. Each skin roughly takes 10 seconds to make, so this might take a bit depending on how many skins you are trying to make at once.

If you are curious, the python script does the following:
1. Create Dialog\English.txt:
    - Copy the template lines for each group and skin.
    - For each of those, formats the {group_name} and {skin_name} placeholders.
2. Create Graphics\:
    - Copies the entire template\Gameplay folder 
    - For each skin, formats the {group_name} and {skin_name} placeholder directory names.
    - For each image in this directory, uses each skin's palette to recolor the sprites
    - For each skin, formats the placeholders in the skin's HairConfig.yaml 
    - For each skin, formats the placeholders in the skin's Sprite.xml
3. In Graphics\Sprites.xml:
    - For each skin, copies the 2 template divs and formats the placeholders.
4. Everest.yaml:
    - Formats the {mod_name} placeholder.
3. In SkinModeHelperConfig.yaml:
    - For each skin, copies the 2 template groups and formats the placeholders.

And there you go. Now you have your very own celeste skin-mod ready to be used.

## Adding the mod to Celeste

1. Zip the mod folder you just made. This is OPTIONAL, it just makes the copying faster.
2. Copy the entire folder/zip to Steam\steamapps\common\Celeste\Mods
3. Launch through Olympus. It should automatically download dependencies, though you might have to restart once.
4. Have fun :>