import { createHash } from "node:crypto";
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const src = join(here, "entry.png");
const data = readFileSync(src);
if (data.length > 1048576) {
  throw new Error(`entry.png too large: ${data.length} bytes`);
}
mkdirSync(outDir, { recursive: true });
const dest = join(outDir, "entry.png");
writeFileSync(dest, data);
const sha = createHash("sha256").update(data).digest("hex");
console.log(`wrote ${dest} ${data.length} bytes sha256=${sha}`);
