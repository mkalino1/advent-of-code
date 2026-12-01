import { generateRulesMap, isUpdateInvalid } from "./common.ts";
import { rules, updates } from "./dataLoad.ts";

const rulesMap = generateRulesMap(rules);

const sum = updates
  .filter((update) => !isUpdateInvalid(update, rulesMap))
  .reduce((sum, update) => sum + update[Math.floor(update.length / 2)], 0);

console.log(sum);
