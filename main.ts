import { readFileSync } from "node:fs";

const text = readFileSync(process.argv[2], "utf8");
if (text === "") process.exit(0);

const lines = text.split("\n");
if (lines.length && lines[lines.length - 1] === "") lines.pop();
lines.reverse();
process.stdout.write(lines.join("\n") + "\n");
