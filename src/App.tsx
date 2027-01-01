import modConfigJson from "./assets/FRG_Valentines.json"
import type { ModConfig } from "./lib/common"
import { runExport } from "./lib/run-export"

const App = () => {

  const run = async () => {
    const modConfig = modConfigJson as ModConfig
    const zip = await runExport(modConfig)
    const blob = await zip.generateAsync({type:"blob"})

    const element = document.createElement("a")
    element.href = URL.createObjectURL(blob)
    element.download = modConfig.modName + ".zip"

    document.body.appendChild(element)
    element.click()
  }

  return (
    <>
      <h1 className="p-8 text-3xl font-bold text-purple-600">
        Celeste Texture Recolor
      </h1>
      <button onClick={run}>
        Download FRG Valentines :D
      </button>
    </>

  )
}

export default App