import { HexColorPicker } from "react-colorful"
import madelinePaletteJson from "./assets/madeline-palette.json"
import ExportButton from "./components/ExportButton"
import { CHOSEN_PARTS, type ChosenPart, type ModConfig, type Palette } from "./lib/types"
import { useEffect, useState } from "react"
import { downloadBlob } from "./lib/download-blob"
import { buildColorMap, buildFullPalette } from "./lib/palette"
import { IMAGES, TEMPLATE_PALETTE } from "./lib/export/template-imports"
import { buildRecoloredImage } from "./lib/image"
import { Jimp, JimpMime, type JimpInstance } from "jimp"

const IMG_DIR = "Graphics/Atlases/Gameplay/characters/{groupName}/{skinName}/"
const imgPaths = [
  "idle00.png",
  "jumpFast00.png",
  "launchRecover06.png",
  "spin12.png",
  "walk_carry_theo07.png"
] as const
const imgs = Promise.all(imgPaths.map(async path => await Jimp.read(IMAGES[IMG_DIR + path]) as JimpInstance))


const NameListItem = ( { nameKey, str, onChange}: {nameKey: string, str: string, onChange: (e: React.ChangeEvent<HTMLInputElement, HTMLInputElement>) => void} ) => {
  return (
    <div className="flex">
      <div className="flex-auto">{nameKey + ": "}</div>
      <input
        type="text"
        value={str}
        onChange={onChange}
        className="bg-gray-600 flex-auto p-1"/>
    </div>
  )
}

const ColorListItem = ( { part, color, onChange }: { part: ChosenPart, color: string, onChange: (color: string) => void }) => {  
  const [open, setOpen] = useState(false)

  return (
        <div className="relative flex justify-evenly">
            <div className="flex-auto">{part + ": "}</div>
            <button onClick={() => setOpen(o => !o)} style={{backgroundColor: color.padStart(7, "#")}} className="flex-auto p-1 text-center">Change</button>
            {open && <>
              <div onClick={() => setOpen(false)} className="fixed inset-0 z-10"/>
              <div className="absolute left-full top-1/2 -translate-y-1/2 z-20">
                <HexColorPicker color={color.padStart(7, "#")} onChange={onChange}/>
              </div>
            </>}
        </div>
    )
}

// preview is slop code, TODO remove later. i just wanted to get a PoC out there
const Preview = ( {palette}: { palette: Palette } ) => {
  const [srcs, setSrcs] = useState<string[]>([])

  useEffect(() => {
    let outdated = false
    const skinPalette = buildFullPalette(palette)
    const colorMap = buildColorMap(TEMPLATE_PALETTE, skinPalette)

    const recolor = async () => {
      const newSrcs = await Promise.all((await imgs).map(img => buildRecoloredImage(img, colorMap).getBase64(JimpMime.png)))
      // the palette may have changed again while this was running
      if (!outdated) setSrcs(newSrcs)
    }
    recolor()

    return () => { outdated = true }
  }, [palette])

  return (
    <div className="flex flex-wrap">
      {srcs.map((src, i) => <img key={imgPaths[i]} src={src} alt={imgPaths[i]} style={{zoom: 5, imageRendering: "pixelated"}}/>)}
    </div>
  )
}

const App = () => {
  const [palette, setPalette] = useState<Palette>(madelinePaletteJson as Palette)
  const [names, setNames] = useState({
    modName: "modName",
    skinName: "skinName",
    skinDisplay: "Skin Name"
  })

  const onColorChange = (part: ChosenPart, color: string) => {
    setPalette(o => ({...o, [part]: color}))
  }

  const modConfig: ModConfig = {
    modName: names.modName,
    groups: [{
      groupName: names.skinName,
      groupDisplay: names.skinDisplay,
      skins: [{
        skinName: names.skinName,
        skinDisplay: names.skinDisplay,
        palette: palette
      }]
    }]
  }

  const handleSave = () => {
    const jsonse = JSON.stringify(modConfig, undefined, 4)
    const blob = new Blob([jsonse], {type: "application/json"})
    downloadBlob(blob, modConfig.modName + ".json")
  }

  return (
    <div className="w-screen h-screen flex flex-col gap-1 bg-gray-400 p-1">
      <div className="flex-none flex gap-1 bg-gray-500">
        <button onClick={handleSave} className="p-1 bg-gray-600 hover:bg-gray-700">
          Save
        </button>
        <ExportButton modConfig={modConfig} className="p-1 bg-gray-600 hover:bg-gray-700">
          Export
        </ExportButton>
      </div>
      <div className="flex-auto flex gap-1">
        <div className="flex-1 flex flex-col gap-1 bg-gray-500">
          {(Object.keys(names) as (keyof typeof names)[]).map( key => <NameListItem key={key} nameKey={key} str={names[key]} onChange={e => setNames(o => ({...o, [key]: e.target.value }))}/>)}
          {CHOSEN_PARTS.map( (part: ChosenPart) => <ColorListItem key={part} part={part} color={palette[part]} onChange={c => onColorChange(part, c)}></ColorListItem>)}
        </div>
        <div className="flex-3 bg-gray-500">
          <Preview palette={palette}/>
        </div>
      </div>
    </div>
  )
}

export default App