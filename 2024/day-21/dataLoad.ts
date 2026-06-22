import * as fs from "fs"

const codes: string[] = fs.readFileSync("2024/day-21/input.txt", "utf8")
  .split(/\r?\n/)

export default codes