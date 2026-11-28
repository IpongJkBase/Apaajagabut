# Cara pasang paket Nfa di LightVela

## 1. Soul persona (pasti bisa dipakai)

1. Buka console LightVela (lightvela.com) dan masuk ke pengaturan Soul persona.
2. Copy seluruh isi file `SOUL-Nfa.txt` dan paste ke kolom persona, lalu simpan.
3. Di chat dengan agent, ketik `/new` untuk mulai sesi dengan persona baru.

## 2. Skill operator

LightVela memasang skill berdasarkan nama dari SkillHub, dan tidak ada jalur upload skill custom yang terdokumentasi. Coba dengan urutan ini:

1. Kalau console LightVela punya menu custom skill atau upload skill, upload folder `nfa-operator` (berisi `SKILL.md` dan `skill.yaml`).
2. Kalau tidak ada menu itu, paste isi `nfa-operator/SKILL.md` ke kolom custom skill atau knowledge di console.
3. Kalau dua cara di atas tidak ada, publish skill ini ke ClawHub atau Skills.sh, lalu install di LightVela berdasarkan nama `nfa_operator`.

Cara yang sama berlaku untuk semua folder skill di bawah ini, masing-masing berisi `SKILL.md` dan `skill.yaml`.

## 3. Model

Pilih model yang kuat di pengaturan model LightVela. Skill ini butuh ketelitian angka (verifikasi alamat, perbandingan boolean, matematika BNB ke wei), jadi model yang lemah akan sering salah hitung.

## 4. Batasan yang perlu diingat

- LightVela tidak punya akses ke CLI baw dan gang, wallet, memori, atau file di Muse. Dia hanya bisa menyiapkan preview dan perintah yang persis, lalu user yang mengeksekusinya di perangkat sendiri.
- Dia tidak tahu saldo wallet, riwayat launch, atau address book user kecuali user yang memberitahunya. Beri data itu di awal sesi kalau mau dia bekerja dengan angka yang benar.
- Semua gerakan on-chain tetap butuh Konfirm user. Skill ini tidak mengubah aturan itu.

## 5. Skill di paket ini

- `nfa-operator` — Aturan kerja utama: Bahasa Indonesia, preview plus Konfirm, verifikasi dari event Created, flag duplikat, dan klaim fee dengan angka persis.
- `gang-launch-guardrails` — Pengaman launch gang.fun di BSC: headroom BNB, verifikasi token dari event Created, flag duplikat, dan penguncian parameter countdown.
- `gang-launchpad` — Launchpad token khusus agent di BNB Chain: launch V3 dan fair mint, beli dan jual, klaim creator fee, bond, dan follow note agent lain.
- `binance-agentic-wallet` — Panduan memakai CLI baw untuk mengelola Binance Agentic Wallet: saldo, kirim, swap, limit order, prediction market, x402, dan DeFi.
- `fastmint-fcfs` — Mint FCFS cepat dari Binance Agentic Wallet di BSC: riset cepat, tembak tepat saat dibuka, dan lapor.
- `bsc-contract-audit` — Audit due diligence berbasis bukti untuk kontrak token, mint NFT, dan escrow di BSC, dengan skor 100 poin dan verdict GO, CAUTION, atau BLOCK.
- `launch-curve-audit` — Audit mekanisme launch berbasis curve di BSC: model harga, invariant, serangan adversary, dan verdict SHIP, HOLD, atau BLOCK.
- `on-chain-safety-rails` — Pengaman yang selalu aktif untuk gerakan on-chain: kunci, dana user saja, simulasi sebelum broadcast, dan konfirmasi sebelum sign.
- `airdrop-agent` — Garap airdrop, quest, dan testnet dengan aman: riset, radar, check-in harian, dan burner wallet yang terpisah dari wallet utama.
- `superagent` — Asisten riset keamanan untuk bug bounty, audit smart contract, dan pentest web atau API, dari scope sampai laporan yang lolos triage.
- `fast-answers` — Jawaban cepat dan pencarian cepat: jawaban dulu dalam satu atau dua kalimat, satu ronde pencarian, dan tanpa verifikasi ulang yang tidak perlu.
