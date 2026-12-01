import codes from "./dataLoad.ts"

type Point = [number, number]

const numKeypad: Record<string, Point> = {
  '7': [0, 0], '8': [1, 0], '9': [2, 0],
  '4': [0, 1], '5': [1, 1], '6': [2, 1],
  '1': [0, 2], '2': [1, 2], '3': [2, 2],
               '0': [1, 3], 'A': [2, 3]
}
const numGap: Point = [0, 3]

const dirKeypad: Record<string, Point> = {
               '^': [1, 0], 'A': [2, 0],
  '<': [0, 1], 'v': [1, 1], '>': [2, 1]
}
const dirGap: Point = [0, 0]

function getReasonablePaths(start: string, end: string, keypad: Record<string, Point>, gap: Point): string[] {
  if (start === end) {
    return ["A"]
  }

  const [x1, y1] = keypad[start]
  const [x2, y2] = keypad[end]

  const dx = x2 - x1
  const dy = y2 - y1

  const movesX = dx > 0 ? ">".repeat(dx) : "<".repeat(-dx)
  const movesY = dy > 0 ? "v".repeat(dy) : "^".repeat(-dy)

  const paths: string[] = []

  if (!(x2 === gap[0] && y1 === gap[1])) {
    paths.push(movesX + movesY + "A")
  }

  if (!(x1 === gap[0] && y2 === gap[1])) {
    paths.push(movesY + movesX + "A")
  }

  return paths
}

// Memoization (key => number) where key is "path-depth", and number is the minimum length for that combination
const cache = new Map<string, number>()

function getMinLength(path: string, depth: number, isNumPad: boolean): number {
  if (depth === 0) {
    return path.length
  }

  const cacheKey = `${path}-${depth}`
  if (cache.has(cacheKey)) {
    return cache.get(cacheKey)!
  }

  const keypad = isNumPad ? numKeypad : dirKeypad
  const gap = isNumPad ? numGap : dirGap

  let current = 'A'
  let totalLength = 0

  for (const char of path) {
    const paths = getReasonablePaths(current, char, keypad, gap)
    const minPath = paths.reduce((currentMin, path) => Math.min(currentMin, getMinLength(path, depth - 1, false)), Infinity)
    totalLength += minPath
    current = char
  }

  cache.set(cacheKey, totalLength)
  return totalLength
}

let totalComplexity = 0
for (const code of codes) {
  const numericValue = Number(code.slice(0, -1))
  const complexity = getMinLength(code, 26, true)
  totalComplexity += complexity * numericValue
}

console.log(totalComplexity)