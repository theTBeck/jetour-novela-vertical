// Busca do Dragão: lê só a pasta canônica (a pasta de cima desta). Motor: ops/project-rag.
import fs from "node:fs/promises";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

export const RAIZ = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const MOTOR = "C:/TheMASTERBeck/repos-cursor/ops/project-rag";
process.env.PROJECT_RAG_ROOT = RAIZ;
process.env.PROJECT_RAG_SLUG = "dragao";
process.env.PROJECT_RAG_PROFILE = "vault";

export const motor = (arquivo) => import(pathToFileURL(`${MOTOR}/${arquivo}`).href);

// O motor só refaz o índice quando um texto fica mais novo que ele. Apagar, renomear
// ou copiar um arquivo antigo não conta: com a lista diferente, o índice é descartado.
export async function descartarSeMudou() {
  const { collectFiles, OUT_FILE } = await motor("build-index.mjs");
  let indice;
  try {
    indice = JSON.parse(await fs.readFile(OUT_FILE, "utf8"));
  } catch {
    return;
  }
  const atuais = new Set(await collectFiles());
  if (indice.fileCount !== atuais.size || indice.entries.some((e) => !atuais.has(e.path))) {
    await fs.rm(OUT_FILE, { force: true });
  }
}
