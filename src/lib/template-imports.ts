import paletteJson from "../assets/template-palette.json"
import type { FullPalette } from "./common"

export const TEMPLATE_PALETTE = paletteJson as FullPalette

// multiple per skin imports
export const INDIVIDUAL_SPRITES_XMLS = import.meta.glob<string>("/src/assets/template/Graphics/*/**/Sprites.xml", {
    eager: true, query: "?raw", import: "default"
})

export const HAIR_CONFIG_YAMLS = import.meta.glob<string>("/src/assets/template/Graphics/**/HairConfig.yaml", {
    eager: true, query: "?raw", import: "default"
})

export const CHARACTER_CONFIG_YAMLS = import.meta.glob<string>("/src/assets/template/Graphics/**/CharacterConfig.yaml", {
    eager: true, query: "?raw", import: "default"
})

export const IMAGES = import.meta.glob<string>("/src/assets/template/Graphics/**/*.png", {
    eager: true, query: "?url", import: "default"
})


// once per mod imports
export const ENGLISH_TXT = import.meta.glob<string>("/src/assets/template/Dialog/English.txt", {
    eager: true, query: "?raw", import: "default"
})

export const SPRITES_XML = import.meta.glob<string>("/src/assets/template/Graphics/Sprites.xml", {
    eager: true, query: "?raw", import: "default"
})

export const EVEREST_YAML = import.meta.glob<string>("/src/assets/template/everest.yaml", {
    eager: true, query: "?raw", import: "default"
})

export const SKIN_MOD_HELPER_CONFIG_YAML = import.meta.glob<string>("/src/assets/template/SkinModHelperConfig.yaml", {
    eager: true, query: "?raw", import: "default"
})