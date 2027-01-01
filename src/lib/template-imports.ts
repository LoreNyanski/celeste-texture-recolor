import paletteJson from "../assets/template-palette.json"
import type { FullPalette } from "./common"

const stripPaths = (contentByPath: Record<string, string>): Record<string, string> => {
    const START_INDEX = "/src/assets/template/".length
    return Object.fromEntries(
        Object.entries(contentByPath).map(
            ([path, content]): [string, string] => [path.slice(START_INDEX), content]
        )
    )
}

// multiple per skin imports
export const INDIVIDUAL_SPRITES_XMLS = stripPaths(import.meta.glob<string>("/src/assets/template/Graphics/*/**/Sprites.xml", {
    eager: true, query: "?raw", import: "default"
}))

export const HAIR_CONFIG_YAMLS = stripPaths(import.meta.glob<string>("/src/assets/template/Graphics/**/HairConfig.yaml", {
    eager: true, query: "?raw", import: "default"
}))

export const CHARACTER_CONFIG_YAMLS = stripPaths(import.meta.glob<string>("/src/assets/template/Graphics/**/CharacterConfig.yaml", {
    eager: true, query: "?raw", import: "default"
}))

export const IMAGES = stripPaths(import.meta.glob<string>("/src/assets/template/Graphics/**/*.png", {
    eager: true, query: "?url", import: "default"
}))


// once per mod imports
export const TEMPLATE_PALETTE = paletteJson as FullPalette

export const ENGLISH_TXT = stripPaths(import.meta.glob<string>("/src/assets/template/Dialog/English.txt", {
    eager: true, query: "?raw", import: "default"
}))

export const SPRITES_XML = stripPaths(import.meta.glob<string>("/src/assets/template/Graphics/Sprites.xml", {
    eager: true, query: "?raw", import: "default"
}))

export const EVEREST_YAML = stripPaths(import.meta.glob<string>("/src/assets/template/everest.yaml", {
    eager: true, query: "?raw", import: "default"
}))

export const SKIN_MOD_HELPER_CONFIG_YAML = stripPaths(import.meta.glob<string>("/src/assets/template/SkinModHelperConfig.yaml", {
    eager: true, query: "?raw", import: "default"
}))