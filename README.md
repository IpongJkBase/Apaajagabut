# Gama Sniper Bot — GIWA Sepolia (testnet)

Bot beli token baru di launch.gamatiles.com sedini mungkin, jual saat nilainya
mencapai target. Dijalankan di mesin pemilik wallet.

## Aturan
- Beli di **detik ke-2** setelah launch (pajak snipe 3%, bukan 25% di detik 1)
- **0,25 ETH** per beli, tanpa batas anggaran — beli terus sampai saldo habis (berhenti beli kalau saldo < 0,26 ETH, sisakan 0,01 ETH buat gas jual)
- Hanya beli token dengan creator fee **<= 5%** (buy tax max 5%)
- TP 75% MATI (29 Nov): user jual manual (mis. `sell-all.py`); CL $90 HIDUP: jual **SEMUA** saat rugi posisi > **$90** dari nilai masuk (harga ETH dari CoinGecko, dicek tiap 5 menit). Posisi bernilai ~$0 langsung dihapus dari daftar tanpa coba jual (token tetap di wallet); CL yang gagal dicoba lagi setelah 10 menit; nonce memakai "pending" supaya tx berurutan tidak bentrok. Atur di `AUTO_TP` / `AUTO_CL` di bot.py/bot-lite.py. (Posisi yang saldonya sudah 0 otomatis dihapus dari daftar saat auto-sell nyala — quote amount 0 selalu revert di kedua route.)
- Dev-buy filter (29 Nov): skip kalau creator sudah pegang > **2%** supply (20 jt token) saat bot mau beli — risiko dump (DODOTFUN 25%, KOPI 35%). Normalnya creator pegang 0–1,4%. Atur di `DEV_MAX_HOLD_PCT`. Batasnya: dev buy yang masuk SETELAH detik ke-2 tidak ketangkap (bot beli di detik 2).
- Token buatan wallet sendiri / wallet utama user di-skip
- Token dari creator yang di-blacklist di-skip (BLACKLIST_CREATORS di tiap file bot, saat ini: 0xbf4856913226944af3ef81ab0a48a81f535e2bf2, 0xc25570c73f68464c55d05892876c971e64510701, 0x400ab21cbbfe4ca7525fb7ee6ad176c0975683de, 0x1c43025775d520db633f3be8698802fadca5bf25, 0xbeef54577f15f5ad20d055872f52440cb859529e, 0xd8a9d2b0abdbab6beea6c6f9b1b7403fa6096ee2, 0xb911378e90b150d559ddeb657c67eac94328801d, 0xd69dc0365987ec4a8095d1676e021a6d3d19358a, 0xc9e05ad468d2f3faecd9976934662a0f38a8b331)

## Snipe tax (sudah terverifikasi dari source code kontrak)
| Waktu beli | Pajak |
|---|---|
| detik 0 (sama detik dengan launch) | 99% |
| detik 1 | 25% |
| detik 2 | 3% |
| detik 3 | 0,4% |
| detik 4 | 0,05% |
| detik 5+ | 0% |

Ditambah 1% platform + creator fee 0–10%. Bot mendeteksi token lewat API
setelah token dibuat, jadi beli paling cepat mendarat di detik 1–2
(pajak 25% / 3%). Pajak 99% praktis tidak terjangkau lewat deteksi API.

## Cara jalan
```bash
# 1. Isi wallet bot dengan 15 ETH testnet dulu (faucet GIWA Sepolia atau
#    transfer dari wallet utama). Wallet bot saat ini hampir kosong (0,002 ETH).
#    Alamat bot: 0xB4F86d2fF7F093081b5aa2E300990C464a5a8815

# 2. Di mesin yang menjalankan bot, set private key HANYA lewat environment
#    (jangan pernah kirim key lewat chat, jangan simpan di file):
export GAMA_SNIPER_KEY='0x...'

# 3. Tes dulu (dry-run: tidak ada transaksi, hanya log):
python3 bot.py

# 4. Kalau sudah yakin, jalankan LIVE:
DRY_RUN=0 python3 bot.py
```

Butuh Python + web3 (`pip install web3`). State tersimpan di `state.json`
(posisi terbuka, total spent, daftar yang sudah dibeli) — bot bisa di-stop
(Ctrl+C) dan dijalankan lagi, posisinya lanjut.

## Jalan di HP saja (Termux, Android)
`bot.py` butuh web3 yang berat dipasang di HP. Pakai **`bot-lite.py`** —
fungsinya sama persis, tapi tanpa web3 (hanya butuh `ecdsa`, pure Python).

```bash
# 1. Install Termux dari F-Droid (BUKAN Play Store — versi Play Store sudah rusak)
#    https://f-droid.org/packages/com.termux/
# 2. Di Termux:
pkg update && pkg install python git
pip install ecdsa
git clone https://github.com/IpongJkBase/Apaajagabut.git
cd Apaajagabut/gama-sniper-bot

# 3. Set key (ketik langsung di HP, jangan kirim ke siapa pun):
export GAMA_SNIPER_KEY='0x...'

# 4. Tes dry-run, lalu live:
python3 bot-lite.py
DRY_RUN=0 python3 bot-lite.py
```

Supaya bot tidak mati saat HP tidur:
```bash
termux-wake-lock
```
Dan di Pengaturan Android → matikan optimasi baterai untuk Termux, dan
biarkan HP tetap online (WiFi/data nyala). Kalau HP mati / sinyal hilang,
bot berhenti — itu risiko jalan di HP. VPS selalu-nyala tetap lebih andal
daripada HP untuk bot 24 jam.

## Keamanan
- Key hanya dibaca dari environment variable, tidak pernah di-print/log.
- Bot hanya memakai wallet 0xB4F86d2fF7F093081b5aa2E300990C464a5a8815.
- Anggaran keras 15 ETH — setelah itu bot berhenti beli (tetap memantau jual).
- `minTokensOut` = 50% dari perkiraan saat deteksi — kalau harga sudah lari
  jauh sebelum transaksi masuk, transaksi revert (tidak beli di harga jelek).
- Ini testnet: ETH-nya tidak ada nilai uang. Jangan pakai bot ini di mainnet
  tanpa audit ulang.

## Bot momentum (`bot-momentum.py` / `bot-lite-momentum.py`)
Bot kedua, jalan terpisah dari sniper (state sendiri: `state-momentum.json`).
- Setiap 5 menit: ambil daftar token dari API, hitung volume 5 menit dari
  selisih volume kumulatif, filter mcap > **$5 juta** (API mcap dalam ETH,
  dikonversi dengan harga ETH saat setting: $1.648 -> ~3.034 ETH), ambil
  5 teratas.
- Beli **0,5 ETH** per token (sekali per token), anggaran total **5 ETH**.
- Jual SEMUA saat nilai posisi >= **1,25x** harga beli (0,625 ETH).
- Token graduated dibeli/dijual lewat launchpad yang sama (launchpad
  meneruskan sendiri ke pool); quote-nya lewat router karena launchpad
  quote revert `QuoteInPool()` untuk token graduated.
- Peringatan: pool top-volume umumnya tipis dan creator fee sering 10% —
  beli 0,5 ETH ke pool tipis bisa rugi ~59% bolak-balik (diukur di CAT,
  28 Nov 2026). Harga harus naik ~58% hanya untuk balik modal di token
  ber-fee 10%, sebelum slippage.

Jalankan (di folder yang sama, setelah `git pull`):
```bash
export GAMA_SNIPER_KEY='0x...'   # key yang sama dengan sniper
python3 bot-lite-momentum.py       # dry-run default ON
DRY_RUN=0 python3 bot-lite-momentum.py   # LIVE
```
Jangan jalankan sniper dan momentum dari folder yang sama secara
bersamaan tanpa memperhatikan saldo: keduanya memakai wallet yang sama,
anggaran terpisah (15 ETH sniper + 5 ETH momentum = 20 ETH total).


## autobuy-aura.py — auto-buy AURA+ (graduated)

Beli AURA+ otomatis dari dev wallet: 500x @ 0,004 ETH (total 2 ETH), tiap
20 detik (~2 jam 47 menit). Per buy di-quote lewat simulasi buy() (quoteBuy
launchpad revert QuoteInPool untuk token graduated), minTokensOut 50%.

    DRY_RUN=1 NUM_BUYS=2 INTERVAL_SEC=2 python3 autobuy-aura.py  # test
    DRY_RUN=0 python3 autobuy-aura.py                              # live

Key dari env GAMA_SNIPER_KEY (jangan tulis di file/chat). Ctrl+C berhenti,
progress tersimpan di autobuy-aura-state.json — jalan ulang lanjut otomatis.
Fee ~11%/buy (10% creator fee masuk wallet personal, 1% platform).
