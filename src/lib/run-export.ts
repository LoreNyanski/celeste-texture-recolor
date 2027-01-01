import JSZip from "jszip";
import { buildColorMap, buildFullPalette, type ModConfig } from "./common";
import { CHARACTER_CONFIG_YAMLS, ENGLISH_TXT, EVEREST_YAML, HAIR_CONFIG_YAMLS, INDIVIDUAL_SPRITES_XMLS, SKIN_MOD_HELPER_CONFIG_YAML, SPRITES_XML, TEMPLATE_PALETTE } from "./template-imports";
import { changeEnglishTxt, changeEverestYaml, changeHairConfigYaml, changeIndividualPath, changeIndividualSpritesXml, changeSkinModHelperConfigYaml, changeSpritesXml } from "./template-edits";

const addModifiedTemplates = (zip: JSZip, contentByPath: Record<string, string>, contentModification: (content: string) => string, pathModification: (path: string) => string = path => path) => {
    for (const [path, content] of Object.entries(contentByPath)) {
        zip.file(pathModification(path), contentModification(content))
    }
}

// not to jerk myself off too much but this is so pretty i genuinely want to cry
export const runExport = (mod: ModConfig): JSZip => {
    const zip = new JSZip()

    addModifiedTemplates(zip, ENGLISH_TXT, c => changeEnglishTxt(c, mod))
    addModifiedTemplates(zip, SPRITES_XML, c => changeSpritesXml(c, mod))
    addModifiedTemplates(zip, EVEREST_YAML, c => changeEverestYaml(c, mod))
    addModifiedTemplates(zip, SKIN_MOD_HELPER_CONFIG_YAML, c => changeSkinModHelperConfigYaml(c, mod))

    for (const group of mod.groups) {
        for (const skin of group.skins) {
            const skinPalette = buildFullPalette(skin.palette)
            const colorMap = buildColorMap(TEMPLATE_PALETTE, skinPalette)
            const toSkinPath = (path: string) => changeIndividualPath(path, group, skin)
            
            addModifiedTemplates(zip, INDIVIDUAL_SPRITES_XMLS, c => changeIndividualSpritesXml(c, group, skin), toSkinPath)
            addModifiedTemplates(zip, CHARACTER_CONFIG_YAMLS, c => c, toSkinPath)
            addModifiedTemplates(zip, HAIR_CONFIG_YAMLS, c => changeHairConfigYaml(c, skinPalette), toSkinPath)
            // images
        }
    }

    return zip
}