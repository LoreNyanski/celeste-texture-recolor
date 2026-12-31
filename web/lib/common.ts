export type InferredBodyPart = "0DHAIR1" | "1DHAIR1" | "2DHAIR1"
export type ChosenBodyPart = "0DHAIR0" | "1DHAIR0" | "2DHAIR0" | "FACE0" | "FACE1" | "FACE2" | "JACKET0" | "JACKET1" | "HANDS0" | "HANDS1" | "PANTS0" | "PANTS1" | "PANTS2" | "SHOE0" | "BACKPACK0" | "BACKPACK1" | "BOTTLE0" | "BOTTLE1"
export type BodyPart = InferredBodyPart | ChosenBodyPart

export type HexStr = string // #FFFFFFFF - I use these
export type HexInt = number // 0xffffffff - jimp uses these

export type Palette = Record<ChosenBodyPart, HexInt>
export type FullPalette = Record<BodyPart, HexInt>
export type Template = Record<BodyPart, HexInt>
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

export const hexIntToHexStr = (hexInt: HexInt): HexStr => {
    return "#" + hexInt.toString(16).padStart(8, "0")
}

export const hexIntToRgbStr = (hexInt: HexInt): string => {
    return hexInt.toString(16).padStart(8, "0").slice(0, 6)
}