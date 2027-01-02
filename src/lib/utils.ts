export const formatString = (template: string, mapping: Record<string, string>): string => {
    return template.replace(/{(\w+)}/g, (match: string, key: string) => {
        return mapping[key] ?? match
    })
}
