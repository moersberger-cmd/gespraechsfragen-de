import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = dirname(fileURLToPath(import.meta.url));
const DATA_PATH = join(__dirname, "gespraechsfragen.json");

export function loadFragen() {
  return JSON.parse(readFileSync(DATA_PATH, "utf8"));
}

export function listKategorien() {
  const map = new Map();
  for (const row of loadFragen()) {
    if (!map.has(row.kategorie_slug)) {
      map.set(row.kategorie_slug, {
        slug: row.kategorie_slug,
        kategorie: row.kategorie,
        anzahl: 0,
        quelle_url: row.quelle_url,
      });
    }
    map.get(row.kategorie_slug).anzahl += 1;
  }
  return [...map.values()];
}

export function getKategorie(slug) {
  const needle = String(slug || "").trim().toLowerCase();
  return loadFragen().filter((row) => row.kategorie_slug.toLowerCase() === needle);
}

export function randomFrage(slug = null) {
  const pool = slug ? getKategorie(slug) : loadFragen();
  if (!pool.length) {
    throw new RangeError(`Unknown category slug: ${slug}`);
  }
  return pool[Math.floor(Math.random() * pool.length)];
}
