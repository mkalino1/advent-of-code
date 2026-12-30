# My Advent of Code Solutions

This repository contains my Advent of Code solutions from several years. Advent of Code is an annual series of daily programming puzzles throughout December. Each puzzle has two parts, and solving them earns stars. The goal of the challenge is to practice problem solving, develop algorithmic thinking, improve programming skills, and have fun comparing solutions with friends.

Solutions are organized by year and day, with the language used listed below.

| Year | Language | Stars earned |
| --- | --- | --- |
| 2026 | Python | 22/24 |
| 2025 | TypeScript | 24/24 |
| 2024 | TypeScript | 50/50 |

## How to run it

Each puzzle requires your personal Advent of Code input. Log in to Advent of Code and save the input for the selected day as `input.txt` file in the corresponding day folder.

Only few solutions require external packages. Install dependencies only when the corresponding year directory contains a `package.json` or `requirements.txt` file.

### Running TypeScript solutions

Install Node.js 22.18.0 or newer to be able to run the TypeScript solutions directly. Then run from the repository root:

```powershell
cd 2025
npm install
node day01/part1.ts
node day01/part2.ts
```

### Running Python solutions

Install Python 3 and run from the repository root:

```powershell
cd 2026
py -m pip install -r requirements.txt
py -m day01.part1
py -m day01.part2
```
