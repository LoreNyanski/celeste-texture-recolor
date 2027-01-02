import { type ReactNode } from "react"
import type { ModConfig } from "../lib/common"
import { runExport } from "../lib/run-export"

type ExportButtonProps = {
    modConfig : ModConfig
    className?: string
    children?: ReactNode
}

const ExportButton = ( { modConfig, className, children }: ExportButtonProps ) => {

  const handleExport = async () => {
    const zip = await runExport(modConfig)
    const blob = await zip.generateAsync({type:"blob"})

    const element = document.createElement("a")
    element.href = URL.createObjectURL(blob)
    element.download = modConfig.modName + ".zip"

    document.body.appendChild(element)
    element.click()
  }

  return (
    <button className={className} onClick={handleExport}>
        {children}
    </button>
  )
}

export default ExportButton