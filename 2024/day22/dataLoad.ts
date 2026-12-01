import * as fs from 'fs'

const initialSecrets: number[] = fs.readFileSync('day22/input.txt', 'utf-8')
  .split(/\r?\n/)
  .map((row: string) => Number(row))

export default initialSecrets