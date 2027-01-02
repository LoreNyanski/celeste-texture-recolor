export const CHOSEN_HAIR_PARTS = ["0DHAIR0", "1DHAIR0", "2DHAIR0"] as const
export type ChosenHairPart = typeof CHOSEN_HAIR_PARTS[number]

export const INFERRED_HAIR_PARTS = ["0DHAIR1", "1DHAIR1", "2DHAIR1"] as const
export type InferredHairPart = typeof INFERRED_HAIR_PARTS[number]

export const CHOSEN_BODY_PARTS = ["FACE0", "FACE1", "FACE2", "JACKET0", "JACKET1", "HANDS0", "HANDS1", "PANTS0", "PANTS1", "PANTS2", "SHOE0", "BACKPACK0", "BACKPACK1", "BOTTLE0", "BOTTLE1"] as const
export type ChosenBodyPart =  typeof CHOSEN_BODY_PARTS[number]

export const CHOSEN_PARTS = [...CHOSEN_HAIR_PARTS, ...CHOSEN_BODY_PARTS] as const
export type ChosenPart = ChosenHairPart | ChosenBodyPart

export const PARTS = [...CHOSEN_PARTS, ...INFERRED_HAIR_PARTS] as const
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