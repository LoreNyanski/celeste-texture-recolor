export const downloadBlob = (blob: Blob, filename: string) => {
    const url = URL.createObjectURL(blob)
    const element = document.createElement("a")
    element.href = url
    element.download = filename

    document.body.appendChild(element)
    element.click()
    element.remove()

    // deferred so the browser has time to start the download
    setTimeout(() => URL.revokeObjectURL(url), 1000)
}
