import { formatString } from "../format-string"
import type { FullPalette, GroupConfig, ModConfig, SkinConfig } from "../types"

// for every file belonging to a single skin
export const buildSkinPath = (path: string, group: GroupConfig, skin: SkinConfig): string => {
    const {skins: _skin, ...groupNames} = group
    const {palette: _pal, ...skinNames} = skin
    return formatString(path, { ...groupNames, ...skinNames})   
}

// twice each skin
export const buildHairConfigYaml = (template: string, palette: FullPalette): string => {
    const colors = Object.fromEntries(
        Object.entries(palette).map(([part, color]) => [part, color.replace("#", "").slice(0, 6)])
    )
    return formatString(template, colors)
}

// twice each skin
export const buildSkinSpritesXml = (template: string, group: GroupConfig, skin: SkinConfig): string => {
    const {skins: _skin, ...groupNames} = group
    const {palette: _pal, ...skinNames} = skin
    return formatString(template, { ...groupNames, ...skinNames})
}



// once each mod
export const buildEnglishTxt = (template: string, mod: ModConfig): string => {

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
export const buildSpritesXml = (template: string, mod: ModConfig): string => {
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
export const buildEverestYaml = (template: string, mod: ModConfig): string => {
    template = template.trim()
    const {groups: _grp, ...modNames} = mod
    return formatString(template, modNames)
}

// once each mod
export const buildSkinModHelperConfigYaml = (template: string, mod: ModConfig): string => {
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