import { type JimpInstance, rgbaToInt, intToRGBA } from "jimp"
import type { ColorMap, HexInt } from "./types"

export const buildRecoloredImage = (img: JimpInstance, colorMap: ColorMap): JimpInstance => {
    const newImg: JimpInstance = img.clone()
    const { data } = newImg.bitmap
    
    newImg.scan((_x, _y, idx) => {
        // find color of pixel
        const hexInt: HexInt = rgbaToInt(
            data[idx],
            data[idx + 1],
            data[idx + 2],
            data[idx + 3]
        )
        // find new color in mapping if any
        const newHexInt = colorMap[hexInt]

        // change pixel to new color if any
        if (newHexInt !== undefined) {
            const {r, g, b, a} = intToRGBA(newHexInt)
            data[idx] = r
            data[idx + 1] = g
            data[idx + 2] = b
            data[idx + 3] = a
        }
    })

    return newImg
}
