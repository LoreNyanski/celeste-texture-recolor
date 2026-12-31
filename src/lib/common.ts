import { cssColorToHex, intToRGBA } from "jimp"

export type ChosenHairPart = "0DHAIR0" | "1DHAIR0" | "2DHAIR0"
export type InferredHairPart = "0DHAIR1" | "1DHAIR1" | "2DHAIR1"
export type ChosenBodyPart =  "FACE0" | "FACE1" | "FACE2" | "JACKET0" | "JACKET1" | "HANDS0" | "HANDS1" | "PANTS0" | "PANTS1" | "PANTS2" | "SHOE0" | "BACKPACK0" | "BACKPACK1" | "BOTTLE0" | "BOTTLE1"
export type ChosenPart = ChosenHairPart | ChosenBodyPart
export type Part = ChosenPart | InferredHairPart

export type HexStr = string // #FFFFFFFF - I use these
export type HexInt = number // 0xffffffff - jimp uses these

export type HairPalette = Record<ChosenHairPart, HexStr>
export type Palette = Record<ChosenPart, HexStr>
export type FullPalette = Record<Part, HexStr>
export type Template = Record<Part, HexStr>
export type ColorMap = Record<HexInt, HexInt>

export type SkinConfig = {
    skin_name: string
    skin_display: string
    palette: Palette
}

export type GroupConfig = {
    group_name: string
    group_display: string
    skins: SkinConfig[]
}

export type ModConfig = {
    mod_name: string
    groups: GroupConfig[]
}

export const formatString = (template: string, mapping: Record<string, string>): string => {
    return template.replace(/{(\w+)}/g, (match: string, key: string) => {
        return mapping[key] ?? match
    })
}

const inferHair = (hair: HexStr): HexStr => {
    const { r, g, b, a } = intToRGBA(cssColorToHex(hair))
    const mult = 0.5255 // 0x86 / 0xFF
    return "#" + [r * mult, g * mult, b * mult, a]
        .map(c => Math.floor(c).toString(16).padStart(2, "0"))
        .join("")
}

export const buildFullPalette = (palette: Palette): FullPalette => ({
    ...palette,
    "0DHAIR1": inferHair(palette["0DHAIR0"]),
    "1DHAIR1": inferHair(palette["1DHAIR0"]),
    "2DHAIR1": inferHair(palette["2DHAIR0"]),
})

export const buildColorMap = (template: Template, palette: FullPalette): ColorMap =>
    Object.fromEntries(
        (Object.keys(template) as Part[]).map(part =>
            [cssColorToHex(template[part]), cssColorToHex(palette[part])]
        )
    )