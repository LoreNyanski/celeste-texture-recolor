import { type ReactNode } from "react"
import { downloadBlob } from "../lib/download-blob"
import { runExport } from "../lib/export/run-export"
import type { ModConfig } from "../lib/types"

type ExportButtonProps = {
    modConfig : ModConfig
    className?: string
    children?: ReactNode
}

const ExportButton = ( { modConfig, className, children }: ExportButtonProps ) => {

  const handleExport = async () => {
    const zip = await runExport(modConfig)
    const blob = await zip.generateAsync({type:"blob"})
    downloadBlob(blob, modConfig.modName + ".zip")
  }

  return (
    <button className={className} onClick={handleExport}>
        {children}
    </button>
  )
}

export default ExportButton