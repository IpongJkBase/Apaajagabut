# Arsip Kerja (Essentials) — IpongJkBase

Arsip tugas yang dikerjakan bersama Muse, di-push ke repo Apaajagabut.
Bot sniper/momentum + site multisend ada di root repo (bot.py, bot-lite.py,
bot-momentum.py, bot-lite-momentum.py, index.html, kol/, kayden-kol/).

Versi ini hanya berisi yang penting (kode, script, data kunci). Data besar
dan file biner tidak ikut karena batas konektor GitHub (~3 MB per push).

## Isi arsip

- `rh-bridge/` — Script withdraw 200 ETH Robinhood Chain testnet -> Sepolia
  (Arbitrum Orbit bridge, challenge 20 blok). Private key HANYA via env var.
- `gang-launches/` — Script build launch token gang.fun (buildNNN.sh,
  script Python) + register `gang-my-tokens.txt` (816 token). Preview JSON
  dan hasil scan fee sebagian sudah naik di push sebelumnya.
- `gamatiles-multisend/` — Script + daftar penerima airdrop AURA+ (999 top
  trader & 3.861 KOL) dan KAYDEN (3.861 KOL).
- `gvibe-forge/index.html` — Export situs Gvibe Forge (versi sebelum v11).
  File v11 `pupple.html` (7,8 MB) terlalu besar untuk konektor ini.
- `anime-short/` — Proyek Remotion short anime + peaceful night (source).
- `gvibe-clip/` — Proyek Remotion klip Gvibe Forge 15 detik (source).
- `shorts-test/` — Pipeline short Steve Jobs: transkrip + hasil (source).
- `makefun/` — Source game bounty make.fun: Astral Harvest (best-game-01,
  submitted), Crescent Bay (gta6-01, submitted), tiny-chess-01 (closed),
  token-radar-01 (submit gagal, perlu 52 baris lagi). Tanpa file data besar.
- `agent-souls/` — Proyek mint Agent Souls (kontrak + deploy package v4 +
  metadata).
- `glyphora-deploy/` — Deploy Glyphora.
- `docs/lightvela-nfa-pack/` — Paket LightVela NFA (panduan).
- `docs/surat-ciwalen/` — Surat permohonan informasi publik Desa Ciwalen
  (source + validasi; file DOCX tidak ikut karena biner).
- `custom-skills/gang_launch_guardrails/` — Skill hasil kerja gang.fun.

## Yang TIDAK masuk arsip (sengaja)

- File biner (logo PNG/JPG, video MP4, ZIP, DOCX) — konektor GitHub ini
  hanya menerima file teks UTF-8.
- File teks tunggal di atas ~3 MB: `pupple.html` (7,8 MB),
  `x-agent-mint.html` (11 MB), `tiny-chess-01-comp.json` (8,1 MB),
  `known-sdk.json` (3,5 MB), `gamatiles-all-traders.json` (4,3 MB).
  File-file ini tetap ada di workspace dan bisa di-upload lewat web GitHub.
- Rahasia: private key, API key, token bot, keypair makefun.
- Info pribadi: MEMORY.md, foto/media pribadi, surat undangan.
- Clone library (three.js, remotion, blender, dsb) — sudah ada di GitHub
  aslinya. node_modules / .venv juga tidak ikut.
- `tiny-chess-01/main.py` — file hasil kompresi/obfuskasi yang mengeksekusi
  kode saat dijalankan; tidak dimasukkan demi keamanan.
- Proyek ExitQms — punya repo sendiri, tidak disentuh.
- Panduan mint (HTML) dan proyek Puppet — ekspor HTML besar, tidak ikut
  di versi essentials.

## Catatan

- Semua alamat wallet di sini adalah data on-chain publik (testnet / BSC).
- Jangan pernah commit private key atau API key ke repo ini.
