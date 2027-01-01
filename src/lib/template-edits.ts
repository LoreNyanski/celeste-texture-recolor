import { type JimpInstance, rgbaToInt, intToRGBA } from "jimp";
import { formatString, type ColorMap, type FullPalette, type GroupConfig, type HexInt, type ModConfig, type SkinConfig } from "./common"

// for every file belonging to a single skin
export const changeIndividualPath = (path: string, group: GroupConfig, skin: SkinConfig): string => {
    const {skins: _skin, ...groupNames} = group
    const {palette: _pal, ...skinNames} = skin
    return formatString(path, { ...groupNames, ...skinNames})   
}

// multiple times each skin
export const recolorImage = (img: JimpInstance, colorMap: ColorMap): JimpInstance => {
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

// twice each skin
export const changeHairConfigYaml = (template: string, palette: FullPalette): string => {
    const colors = Object.fromEntries(
        Object.entries(palette).map(([part, color]) => [part, color.replace("#", "").slice(0, 6)])
    )
    return formatString(template, colors)
}

// twice each skin
export const changeIndividualSpritesXml = (template: string, group: GroupConfig, skin: SkinConfig): string => {
    const {skins: _skin, ...groupNames} = group
    const {palette: _pal, ...skinNames} = skin
    return formatString(template, { ...groupNames, ...skinNames})
}



// once each mod
export const changeEnglishTxt = (template: string, mod: ModConfig): string => {

    const [groupTemplate, skinTemplate] = template.split("<!-- Separator -->").map((value) => value.trim())
    const sections: string[] = []

    mod.groups.forEach(group => {
        const {skins: _skin, ...groupNames} = group
        sections.push(formatString(groupTemplate, groupNames))
        group.skins.forEach(skin => {
            const {palette: _pal, ...skinNames} = skin
            sections.push(formatString(skinTemplate, {...groupNames, ...skinNames}))
        })
    });

    return sections.join("\n")
}

// once each mod
export const changeSpritesXml = (template: string, mod: ModConfig): string => {
    const [comment, header, skinTemplate, end] = template.split("<!-- Separator -->").map((value) => value.trim())
    const sections: string[] = [comment]


    sections.push(formatString(header, {
        "groupName" : mod.groups[0]?.groupName,
        "skinName" : mod.groups[0]?.skins[0]?.skinName
    }))

    mod.groups.forEach(group => {
        const {skins: _skin, ...groupNames} = group
        group.skins.forEach(skin => {
            const {palette: _pal, ...skinNames} = skin
            sections.push(formatString(skinTemplate, {...groupNames, ...skinNames}))
        })
    });  

    sections.push(end)
    return sections.join("\n\n")
}

// once each mod
export const changeEverestYaml = (template: string, mod: ModConfig): string => {
    template = template.trim()
    const {groups: _grp, ...modNames} = mod
    return formatString(template, modNames)
}

// once each mod
export const changeSkinModHelperConfigYaml = (template: string, mod: ModConfig): string => {
    template = template.trim()
    const sections: string[] = []

    mod.groups.forEach(group => {
        const {skins: _skin, ...groupNames} = group
        group.skins.forEach(skin => {
            const {palette: _pal, ...skinNames} = skin
            sections.push(formatString(template, {...groupNames, ...skinNames}))
        })
    });

    return sections.join("\n\n")
}