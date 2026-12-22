// Post-render hook (executed via Quarto's built-in Deno runtime with zero external imports):
// Renders each standalone Manuscript project in `lectures/<stem>/`
// whenever `index.qmd` or `_quarto.yml` is newer than `<output-dir>/lectures/<stem>/index.html`
// (or when QUARTO_PROJECT_RENDER_ALL === "1"), and copies `_manuscript/` into `<output-dir>/lectures/<stem>/`.

async function statOrNull(p: string): Promise<Deno.FileInfo | null> {
  try {
    return await Deno.stat(p);
  } catch {
    return null;
  }
}

async function pathExists(p: string): Promise<boolean> {
  return (await statOrNull(p)) !== null;
}

async function copyDir(src: string, dest: string): Promise<void> {
  await Deno.mkdir(dest, { recursive: true });
  for await (const entry of Deno.readDir(src)) {
    const s = `${src}/${entry.name}`;
    const d = `${dest}/${entry.name}`;
    if (entry.isDirectory) {
      await copyDir(s, d);
    } else if (entry.isFile) {
      await Deno.copyFile(s, d);
    }
  }
}

const renderAll = Deno.env.get("QUARTO_PROJECT_RENDER_ALL") === "1";
const outDir = Deno.env.get("QUARTO_PROJECT_OUTPUT_DIR") ?? "_site";
const lecturesDir = "lectures";

const dirs: string[] = [];
for await (const entry of Deno.readDir(lecturesDir)) {
  if (entry.isDirectory) dirs.push(entry.name);
}
dirs.sort();

for (const name of dirs) {
  const projDir = `${lecturesDir}/${name}`;
  const ymlStat = await statOrNull(`${projDir}/_quarto.yml`);
  const qmdStat = await statOrNull(`${projDir}/index.qmd`);
  if (!ymlStat || !qmdStat) continue;

  const targetDir = `${outDir}/lectures/${name}`;
  const targetStat = await statOrNull(`${targetDir}/index.html`);

  if (!renderAll && targetStat?.mtime) {
    const srcMtime = Math.max(
      qmdStat.mtime?.getTime() ?? 0,
      ymlStat.mtime?.getTime() ?? 0,
    );
    if (targetStat.mtime.getTime() >= srcMtime) {
      continue;
    }
  }

  console.log(`[manuscripts] Rendering ${projDir} ...`);
  const cmd = new Deno.Command("quarto", {
    args: ["render"],
    cwd: projDir,
    stdout: "inherit",
    stderr: "inherit",
  });
  const status = await cmd.output();
  if (!status.success) {
    console.error(`[manuscripts] Failed rendering ${projDir} (exit ${status.code})`);
    Deno.exit(status.code);
  }

  await copyDir(`${projDir}/_manuscript`, targetDir);

  for (const tmp of ["_manuscript", ".quarto"]) {
    const p = `${projDir}/${tmp}`;
    if (await pathExists(p)) {
      await Deno.remove(p, { recursive: true });
    }
  }
}
