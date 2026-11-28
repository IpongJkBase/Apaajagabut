// Entry point for the token radar: one snapshot in, a ranked board and a dashboard out.
//
//   MAKEFUN_OUTPUT_DIR=out node main.ts --input <snapshot.json>
//
// Reads one sealed snapshot, scores it with the radar-3 model, and writes the board and the
// dashboard to the output directory. No network at any point: the program reads only the snapshot
// it is given and the dashboard it carries. It runs twice and writes the same bytes twice.

import { readFileSync, existsSync, statSync, mkdirSync, cpSync, rmSync, readdirSync, writeFileSync } from 'node:fs';
import { join, basename, resolve } from 'node:path';
import { createHash } from 'node:crypto';
import { parseSnapshot, buildRadar, boardIssue, dataScript, MODEL_VERSION } from './lib/model.ts';

const TEXT_MAX_BYTES = 65_536;
const SCREENSHOTS_MAX = 4;
const SCREENSHOT_MAX_BYTES = 512 * 1024;
const DASHBOARD_MAX_FILES = 400;
const DASHBOARD_MAX_BYTES = 4 * 1024 * 1024;
const BOARD_MAX_BYTES = 8 * 1024 * 1024;

const ROOT = process.cwd();

interface DashboardFile {
  name: string;
  bytes: number;
  sha256: string;
}

interface Dossier {
  board_sha256: string;
  dashboard: DashboardFile[];
  screenshots: string[];
  dossier_sha256: string;
  model_version: string;
  board_size: number;
  rows: number;
  columns: number;
  data_rows: number;
  data_columns: number;
  text_bytes: number;
  output_sha256: string;
  board_file: string;
  generated_at: string;
}

function error(message: string, status = 1): never {
  console.error(`token-radar: ${message}`);
  process.exit(status);
}

function sha256Bytes(bytes: Buffer): string {
  return createHash('sha256').update(bytes).digest('hex');
}

function sha256File(path: string): string {
  return sha256Bytes(readFileSync(path));
}

function parseArgs(argv: string[]): { input: string; output: string } {
  let input = '';
  let output = process.env.MAKEFUN_OUTPUT_DIR ?? 'out';
  for (let i = 0; i < argv.length; i++) {
    if (argv[i] === '--input') {
      input = argv[++i] ?? '';
    } else if (argv[i] === '--help') {
      console.log('Usage: MAKEFUN_OUTPUT_DIR=out node main.ts --input <snapshot.json>');
      process.exit(0);
    } else if (argv[i]?.startsWith('--input=')) {
      input = argv[i]!.slice('--input='.length);
    }
  }
  if (!input) error('missing --input <snapshot.json>');
  return { input, output };
}

function main(): void {
  const { input, output } = parseArgs(process.argv.slice(2));

  const inputPath = resolve(input);
  if (!existsSync(inputPath)) error(`no such file: ${inputPath}`);
  if (!statSync(inputPath).isFile()) error(`not a file: ${inputPath}`);
  const raw = readFileSync(inputPath, 'utf8');
  const snapshot = parseSnapshot(raw);

  const { board, radar } = buildRadar(snapshot);
  const issue = boardIssue(board, snapshot);
  if (issue !== null) error(`the board fails its own check: ${issue}`);

  const outDir = resolve(output);
  if (existsSync(outDir)) rmSync(outDir, { recursive: true, force: true });
  mkdirSync(outDir, { recursive: true });
  mkdirSync(join(outDir, 'dashboard'), { recursive: true });
  mkdirSync(join(outDir, 'screenshots'), { recursive: true });

  const boardJson = Buffer.from(`${JSON.stringify(board, null, 2)}\n`, 'utf8');
  if (boardJson.byteLength > BOARD_MAX_BYTES) error(`board.json is ${boardJson.byteLength} bytes: the gate takes 8 MiB at most`);
  writeFileSync(join(outDir, 'board.json'), boardJson);

  const dataJs = Buffer.from(dataScript(radar), 'utf8');
  writeFileSync(join(outDir, 'dashboard', 'data.js'), dataJs);
  const dashboardSrc = join(ROOT, 'dashboard');
  if (!existsSync(dashboardSrc)) error('no dashboard/ directory beside main.ts');
  for (const name of readdirSync(dashboardSrc)) {
    cpSync(join(dashboardSrc, name), join(outDir, 'dashboard', name));
  }

  const screenshotsSrc = join(ROOT, 'screenshots');
  if (existsSync(screenshotsSrc)) {
    const names = readdirSync(screenshotsSrc).filter((n) => /\.(png|jpe?g)$/i.test(n)).sort();
    for (const n of names) cpSync(join(screenshotsSrc, n), join(outDir, 'screenshots', n));
  }

  const dossier = buildDossier(outDir, boardJson, snapshot.as_of);
  const dossierJson = Buffer.from(`${JSON.stringify(dossier, null, 2)}\n`, 'utf8');
  writeFileSync(join(outDir, 'dossier.json'), dossierJson);

  console.log(`board: ${board.length} rows (${radar.watchlist_size} watchlist, ${radar.early_size} early), ${radar.live_size} live`);
  console.log(`model: ${MODEL_VERSION}, peer global ${radar.model.peer_global}, ${Object.keys(radar.model.peer_multiples).length} category peers`);
  console.log(`top: ${board[0]!.name} ${usd(board[0]!.implied_value_usd)} (${board[0]!.slug})`);
  console.log(`dossier: ${dossierJson.byteLength} bytes, text ${dossier.text_bytes} bytes, output ${dossier.output_sha256.slice(0, 16)}`);
  console.log(`wrote ${outDir}`);
}

function usd(n: number): string {
  return `$${n.toLocaleString('en-US')}`;
}

/** The dashboard's files, relative names, byte counts and hashes: the gate's dashboard check. */
function dashboardFiles(dashboardDir: string): DashboardFile[] {
  const names = readdirSync(dashboardDir).filter((n) => statSync(join(dashboardDir, n)).isFile()).sort();
  return names.map((name) => {
    const buf = readFileSync(join(dashboardDir, name));
    return { name, bytes: buf.byteLength, sha256: sha256Bytes(buf) };
  });
}

/**
 * The dossier: the board's hash, the dashboard's files, the screenshots, and a hash of the
 * directory's files (board.json + dashboard/* + screenshots/*), so a rebuilt directory is
 * byte-for-byte the same and a changed file is a changed hash.
 *
 * Determinism is part of the contract: `generated_at` is the snapshot's own date, never the wall
 * clock, so two runs write the same bytes. The dossier's own hash is over the dossier with the
 * hash field blanked, the same canonical form any re-reader computes.
 */
function buildDossier(outDir: string, boardJson: Buffer, asOf: string): Dossier {
  const dashboardDir = join(outDir, 'dashboard');
  const dashboard = dashboardFiles(dashboardDir);
  const dashboardBytes = dashboard.reduce((a, f) => a + f.bytes, 0);
  if (dashboard.length > DASHBOARD_MAX_FILES) error(`the dashboard has ${dashboard.length} files: the gate takes 400 at most`);
  if (dashboardBytes > DASHBOARD_MAX_BYTES) error(`the dashboard is ${dashboardBytes} bytes: the gate takes 4 MiB at most`);
  const indexPath = join(dashboardDir, 'index.html');
  if (!existsSync(indexPath)) error('the dashboard has no index.html');
  const index = readFileSync(indexPath, 'utf8');
  if (!/<link[^>]*href="[^"]*\.css"/.test(index)) error('index.html names no .css file');
  if (!/<script[^>]*src="[^"]*\.js"/.test(index)) error('index.html names no .js file');
  for (const name of readdirSync(dashboardDir)) {
    const text = readFileSync(join(dashboardDir, name), 'utf8');
    if (/https?:\/\//.test(text)) error(`the dashboard's ${name} carries a link the page will fetch: the gate takes no http`);
  }
  const text = dashboard.map((f) => readFileSync(join(dashboardDir, f.name), 'utf8')).join('\n');
  const textBytes = Buffer.byteLength(text, 'utf8');
  if (textBytes > TEXT_MAX_BYTES) error(`the dashboard's text is ${textBytes} bytes: the dossier takes 65,536 at most`);

  const screenshotsDir = join(outDir, 'screenshots');
  const screenshots = readdirSync(screenshotsDir).filter((n) => /\.(png|jpe?g)$/i.test(n)).sort();
  if (screenshots.length < 3 || screenshots.length > SCREENSHOTS_MAX) error(`the dossier has ${screenshots.length} screenshots: the gate takes 3 or 4`);
  for (const name of screenshots) {
    const size = statSync(join(screenshotsDir, name)).size;
    if (size > SCREENSHOT_MAX_BYTES) error(`the screenshot ${name} is ${size} bytes: the gate takes 512 KiB at most`);
  }

  const files: string[] = ['board.json'];
  for (const f of dashboard) files.push(`dashboard/${f.name}`);
  for (const n of screenshots) files.push(`screenshots/${n}`);
  const hash = createHash('sha256');
  for (const rel of files) hash.update(rel).update('\0').update(readFileSync(join(outDir, rel))).update('\0');
  const outputSha = hash.digest('hex');

  const dossier: Dossier = {
    board_sha256: sha256Bytes(boardJson),
    dashboard,
    screenshots,
    dossier_sha256: '',
    model_version: MODEL_VERSION,
    board_size: 0,
    rows: 0,
    columns: 0,
    data_rows: 0,
    data_columns: 0,
    text_bytes: textBytes,
    output_sha256: outputSha,
    board_file: 'board.json',
    generated_at: '',
  };
  const board = JSON.parse(boardJson.toString('utf8')) as { length: number }[];
  dossier.board_size = board.length;
  dossier.rows = board.length;
  dossier.columns = 18;
  dossier.data_rows = board.length;
  dossier.data_columns = 18;
  // The snapshot's own date, not the wall clock: two runs must write identical bytes.
  dossier.generated_at = `${asOf}T00:00:00Z`;
  const body = Buffer.from(`${JSON.stringify({ ...dossier, dossier_sha256: '' }, null, 2)}\n`, 'utf8');
  dossier.dossier_sha256 = sha256Bytes(body);
  return dossier;
}

main();
