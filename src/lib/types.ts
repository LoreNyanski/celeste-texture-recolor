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
export type ColorMap = Record<HexInt, HexInt>

export type SkinConfig = {
    skinName: string
    skinDisplay: string
    palette: Palette
}

export type GroupConfig = {
    groupName: string
    groupDisplay: string
    skins: SkinConfig[]
}

export type ModConfig = {
    modName: string
    groups: GroupConfig[]
}
