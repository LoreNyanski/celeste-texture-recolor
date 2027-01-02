import JSZip from "jszip";
import { buildColorMap, buildFullPalette } from "../palette";
import { buildRecoloredImage } from "../image";
import type { ModConfig } from "../types";
import { CHARACTER_CONFIG_YAMLS, ENGLISH_TXT, EVEREST_YAML, HAIR_CONFIG_YAMLS, IMAGES, SKIN_SPRITES_XMLS, SKIN_MOD_HELPER_CONFIG_YAML, SPRITES_XML, TEMPLATE_PALETTE } from "./template-imports";
import { buildEnglishTxt, buildEverestYaml, buildHairConfigYaml, buildSkinPath, buildSkinSpritesXml, buildSkinModHelperConfigYaml, buildSpritesXml } from "./template-edits";
import { Jimp, JimpMime, type JimpInstance } from "jimp";

// browsers refuse too many requests at once grrrr
const LOAD_BATCH_SIZE = 50

const loadImages = async (urlByPath: Record<string, string>): Promise<Record<string, JimpInstance>> => {
    const entries = Object.entries(urlByPath)
    const imgByPath: Record<string, JimpInstance> = {}

    for (let i = 0; i < entries.length; i += LOAD_BATCH_SIZE) {
        const batch = entries.slice(i, i + LOAD_BATCH_SIZE)
        await Promise.all(batch.map(async ([path, url]) => {
            imgByPath[path] = await Jimp.read(url) as JimpInstance
        }))
    }

    return imgByPath
}

const addModifiedTemplates = (zip: JSZip, contentByPath: Record<string, string>, contentModification: (content: string) => string, pathModification: (path: string) => string = path => path) => {
    for (const [path, content] of Object.entries(contentByPath)) {
        zip.file(pathModification(path), contentModification(content))
    }
}

// not to jerk myself off too much but this is so pretty i genuinely want to cry
export const runExport = async (mod: ModConfig): Promise<JSZip> => {
    const zip = new JSZip()

    const imgByPath = await loadImages(IMAGES)

    addModifiedTemplates(zip, ENGLISH_TXT, c => buildEnglishTxt(c, mod))
    addModifiedTemplates(zip, SPRITES_XML, c => buildSpritesXml(c, mod))
    addModifiedTemplates(zip, EVEREST_YAML, c => buildEverestYaml(c, mod))
    addModifiedTemplates(zip, SKIN_MOD_HELPER_CONFIG_YAML, c => buildSkinModHelperConfigYaml(c, mod))

    for (const group of mod.groups) {
        for (const skin of group.skins) {
            const skinPalette = buildFullPalette(skin.palette)
            const colorMap = buildColorMap(TEMPLATE_PALETTE, skinPalette)
            const toSkinPath = (path: string) => buildSkinPath(path, group, skin)

            addModifiedTemplates(zip, SKIN_SPRITES_XMLS, c => buildSkinSpritesXml(c, group, skin), toSkinPath)
            addModifiedTemplates(zip, CHARACTER_CONFIG_YAMLS, c => c, toSkinPath)
            addModifiedTemplates(zip, HAIR_CONFIG_YAMLS, c => buildHairConfigYaml(c, skinPalette), toSkinPath)

            for (const [path, img] of Object.entries(imgByPath)) {
                const imgBuffer = await buildRecoloredImage(img, colorMap).getBuffer(JimpMime.png)
                zip.file(toSkinPath(path), imgBuffer)
            }
        }
    }

    return zip
}