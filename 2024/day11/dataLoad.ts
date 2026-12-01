import * as fs from "fs"

const rawData: string = fs.readFileSync("day11/input.txt", "utf8")
const inputNumbers: number[] = rawData.split(' ').map(Number)

export { inputNumbers }
