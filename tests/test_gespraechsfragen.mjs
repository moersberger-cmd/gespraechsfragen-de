import test from "node:test";
import assert from "node:assert/strict";
import { loadFragen, listKategorien, getKategorie, randomFrage } from "../gespraechsfragen.mjs";

test("loads 405 questions across 10 categories", () => {
  assert.equal(loadFragen().length, 405);
  assert.equal(listKategorien().length, 10);
});

test("getKategorie and randomFrage work", () => {
  assert.equal(getKategorie("36-fragen-zum-verlieben").length, 36);
  const q = randomFrage("kennenlernfragen-team");
  assert.ok(q.frage.length > 5);
});
