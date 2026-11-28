# Gama Sniper Bot — GIWA Sepolia (testnet)

Bot beli token baru di launch.gamatiles.com sedini mungkin, jual saat nilainya
mencapai target. Dijalankan di mesin pemilik wallet.

## Aturan
- Beli di **detik ke-2** setelah launch (pajak snipe 3%, bukan 25% di detik 1)
- **0,3 ETH** per beli, total anggaran **5 ETH** (~16 beli)
- Jual SEMUA saat nilai posisi **>= 0,5 ETH**
- Tidak ada stop-loss — posisi yang tidak mencapai target tetap terbuka
- Token buatan wallet sendiri / wallet utama user di-skip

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
# 1. Isi wallet bot dengan 5 ETH testnet dulu (faucet GIWA Sepolia atau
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

## Keamanan
- Key hanya dibaca dari environment variable, tidak pernah di-print/log.
- Bot hanya memakai wallet 0xB4F86d2fF7F093081b5aa2E300990C464a5a8815.
- Anggaran keras 5 ETH — setelah itu bot berhenti beli (tetap memantau jual).
- `minTokensOut` = 50% dari perkiraan saat deteksi — kalau harga sudah lari
  jauh sebelum transaksi masuk, transaksi revert (tidak beli di harga jelek).
- Ini testnet: ETH-nya tidak ada nilai uang. Jangan pakai bot ini di mainnet
  tanpa audit ulang.
