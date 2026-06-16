import * as fs from 'fs'

const groups = fs.readFileSync('./2024/day-25/input.txt', 'utf8').split('\r\n\r\n')
const locks: number[][] = []
const keys: number[][] = []

for (const group of groups) {
  const board = group.split('\r\n') as string[]
  const counters = []

  for (let x = 0; x < 5; x++) {
    let counter = -1
    for (let y = 0; y < board.length; y++)
      if (board[y][x] === '#')
        counter++

    counters.push(counter)
  }

  if (board[0] == '#####') {
    locks.push(counters)
  } else {
    keys.push(counters)
  }
}

export { locks, keys }