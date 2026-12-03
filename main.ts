import { copyFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';

// The finished image ships with the entry; runtime requires no network or packages.
const output = process.env.MAKEFUN_OUTPUT_DIR || '/output';
mkdirSync(output, { recursive: true });
copyFileSync(new URL('./entry.png', import.meta.url), join(output, 'entry.png'));
