import * as fs from 'fs'

type Link = {
    a: string,
    b: string
}

const links: Link[] = fs.readFileSync('day23/input.txt', 'utf8')
    .split(/\r?\n/)
    .map((row: string) => {
        const [ a, b ] = row.split('-')
        return { a, b }
    })

export default links