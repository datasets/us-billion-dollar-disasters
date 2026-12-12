// Download NOAA NCEI's U.S. Billion-Dollar Weather and Climate Disasters event list into archive/.
//   node scripts/fetch.mjs        (no dependencies; Node 18+)
// Also archives the product's home page (for the citation). Writes archive/sources.json.

import { createHash } from "node:crypto";
import { writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const ARCHIVE = join(dirname(fileURLToPath(import.meta.url)), "..", "archive");
const UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)";
const FILES = [
  ["https://www.ncei.noaa.gov/access/billions/events-US-1980-2024.csv", "events-US-1980-2024.csv", true],
  ["https://www.ncei.noaa.gov/access/billions/", "billions-home.html", false],
];
const files = [];
for (const [url, name, required] of FILES) {
  const res = await fetch(url, { headers: { "User-Agent": UA } });
  if (!res.ok) { if (required) throw new Error(`${url}: HTTP ${res.status}`); console.warn(`${url}: HTTP ${res.status}, skipped`); continue; }
  const buf = Buffer.from(await res.arrayBuffer());
  if (required && !buf.toString("utf8").startsWith("Weather and Climate Billion-Dollar Disasters")) throw new Error("unexpected events file");
  writeFileSync(join(ARCHIVE, name), buf);
  files.push({ name, url, bytes: buf.length, sha256: createHash("sha256").update(buf).digest("hex") });
}
writeFileSync(join(ARCHIVE, "sources.json"), JSON.stringify({ retrieved: new Date().toISOString().slice(0, 10), userAgent: UA, files }, null, 2) + "\n");
console.log(files.map((f) => `${f.name}: ${f.bytes} bytes`).join("\n"));
