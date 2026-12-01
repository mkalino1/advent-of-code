import * as fs from "fs"

const codes: string[] = fs.readFileSync("day21/input.txt", "utf8")
  .split(/\r?\n/)

export default codes