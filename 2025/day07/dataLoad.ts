import * as fs from 'fs'

const rows: string[] = fs
  .readFileSync("day07/input.txt", "utf8")
  .split(/\r?\n/)

export default rows