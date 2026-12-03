// Entry for make.fun bounty news-image-20261203.
// Copies the pre-drawn entry.png beside this file into the output
// directory (MAKEFUN_OUTPUT_DIR, default "out"). No network, no
// randomness. The output directory itself is never deleted: only
// created when missing, because on the grader it is a mount.
import { copyFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const here = fileURLToPath(new URL(".", import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "out";
mkdirSync(outDir, { recursive: true });
copyFileSync(join(here, "entry.png"), join(outDir, "entry.png"));
console.log("copied entry.png to " + join(outDir, "entry.png"));
