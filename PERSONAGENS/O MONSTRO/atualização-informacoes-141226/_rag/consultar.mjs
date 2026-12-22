#!/usr/bin/env node
// Uso: node "_rag/consultar.mjs" "sua pergunta"
import { descartarSeMudou, motor } from "./comum.mjs";

const pergunta = process.argv.slice(2).join(" ").trim();
if (!pergunta) {
  console.error('uso: node consultar.mjs "sua pergunta"');
  process.exit(2);
}
await descartarSeMudou();
const { queryRoot } = await motor("query.mjs");
console.log(await queryRoot(pergunta));
