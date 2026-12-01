import { keys, locks } from "./dataLoad.ts";

let counter = 0

function checkOverlapping(lock: number[], key: number[]) {
  for (let i = 0; i < 5; i++)
    if (lock[i] + key[i] > 5) return
  counter++
}

for (const lock of locks)
  for (const key of keys)
    checkOverlapping(lock, key)

console.log(counter)