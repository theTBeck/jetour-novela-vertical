#!/usr/bin/env node
// Servidor MCP "dragao-rag": dragao_rag_query, dragao_read_note, dragao_list_notes, dragao_index_status.
import { watch } from "node:fs";
import { RAIZ, descartarSeMudou, motor } from "./comum.mjs";

await descartarSeMudou();
let espera;
watch(RAIZ, { recursive: true }, (tipo, nome) => {
  if (!nome || String(nome).startsWith(".project-rag")) return;
  clearTimeout(espera);
  espera = setTimeout(() => descartarSeMudou().catch(() => {}), 1500);
}).unref();
await motor("mcp-server.mjs");
