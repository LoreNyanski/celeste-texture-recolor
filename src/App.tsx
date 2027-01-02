import modConfigJson from "./assets/FRG_Valentines.json"
import ExportButton from "./components/ExportButton"
import type { ModConfig } from "./lib/common"

const App = () => {
  const modConfig = modConfigJson as ModConfig

  return (
    <>
      <h1 className="p-8 text-3xl font-bold text-purple-600">
        Celeste Texture Recolor
      </h1>
      <ExportButton modConfig={modConfig}>
        Download FRG Valentines :D
      </ExportButton>
    </>

  )
}

export default App