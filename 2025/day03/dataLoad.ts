import * as fs from 'fs'

const banks: number[][] = fs.readFileSync('day03/input.txt', 'utf-8')
  .split(/\r?\n/)
  .map(row => row.split('').map(Number))

export default banks