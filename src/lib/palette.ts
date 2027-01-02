import { cssColorToHex, intToRGBA } from "jimp"
import type { ColorMap, FullPalette, HexStr, Palette, Part } from "./types"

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

export const buildColorMap = (fromPalette: FullPalette, toPalette: FullPalette): ColorMap =>
    Object.fromEntries(
        (Object.keys(fromPalette) as Part[]).map(part =>
            [cssColorToHex(fromPalette[part]), cssColorToHex(toPalette[part])]
        )
    )
