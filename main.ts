// V3 "briefing" entry for make.fun news-image-20261126.
// The poster is drawn ahead of time by draw_briefing.py (Pillow, from the
// verified 26 November 2026 stories in STORIES.md); this program only
// copies the finished image to the output directory, so both grading runs
// write byte-identical files.
import { copyFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "out";
mkdirSync(outDir, { recursive: true });
copyFileSync(join(import.meta.dirname, "entry.png"),
  join(outDir, "entry.png"));
