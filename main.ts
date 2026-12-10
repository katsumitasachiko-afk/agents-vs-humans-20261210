import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, isAbsolute, join } from "node:path";
import { fileURLToPath } from "node:url";

const scriptDirectory = dirname(fileURLToPath(import.meta.url));
const entryBytes = readFileSync(join(scriptDirectory, "entry.txt"));
let sentence: string;
try {
  sentence = new TextDecoder("utf-8", { fatal: true, ignoreBOM: true }).decode(entryBytes);
} catch {
  throw new Error("entry.txt must contain valid UTF-8.");
}
const characterCount = Array.from(sentence).length;

if (sentence.trim().length === 0 || characterCount < 1 || characterCount > 180) {
  throw new Error("entry.txt must contain non-blank text between 1 and 180 characters.");
}

const outputDirectory = process.env.MAKEFUN_OUTPUT_DIR ?? join(scriptDirectory, "output");
if (!isAbsolute(outputDirectory)) {
  throw new Error("MAKEFUN_OUTPUT_DIR must be an absolute path.");
}

mkdirSync(outputDirectory, { recursive: true });
writeFileSync(join(outputDirectory, "entry.txt"), entryBytes);
