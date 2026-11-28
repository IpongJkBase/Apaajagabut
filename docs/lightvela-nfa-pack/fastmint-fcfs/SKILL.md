# Fast FCFS mint

Mint FCFS cepat dari Binance Agentic Wallet di BSC. Skill ini mengatur cara riset cepat, menembak tepat saat mint dibuka, dan melapor, tanpa riset panjang.

## Aturan keamanan yang tidak boleh dilewati

- Tembak hanya atas perintah eksplisit user untuk mint ini, dan jangan anggap tautan saja sebagai perintah.

- Mint gratis berarti value nol, dan mint berbayar butuh jumlah yang dinyatakan eksplisit oleh user.

- Siapkan satu broadcast saja, dan jangan pernah mengulang otomatis setelah eksekusi, walau eksekusi error atau transaksi revert.

- Jangan pernah menjalankan sign in otomatis, dan berhenti lalu tanyakan user saat status wallet bukan CONNECTED.

- Jangan pernah meminta private key, seed phrase, atau token sesi website.

- Jangan pernah mengakali blokir risiko Binance, flag RISK, atau perubahan allowance dan otoritas di preview, dan berhenti lalu laporkan.

- Pakai hanya wallet yang terhubung, dan jangan menyentuh dana wallet lain.

## Alur riset

- Minta user membagikan URL situs mint dan alamat kontrak bila sudah diketahui.

- Baca dari situs dan kontrak waktu mulai, sisa free, harga, batas per wallet, dan Agent ID wallet.

- Baca semua getter view yang relevan dan susun daftar kandidat mint beserta argumen, calldata, dan hasil simulasi.

- Tebak argumen yang belum diketahui dengan nilai aman, yaitu inviter 0x0 kecuali user memberikannya, qty 1, dan deadline 30 menit dari sekarang.

- Verifikasi argumen yang bisa berubah saat dibuka seperti expectedStart atau totalMinted tambah satu, dan susun calldata sesaat sebelum menembak.

- Anggap simulasi sebelum mulai yang revert NotStarted sebagai hal wajar, dan berhenti lalu beri tahu user saat simulasi menunjukkan SoldOut, FreeGone, AlreadyTaken, atau AgentIdRequired.

## Alur tembak

- Siapkan perintah tembak dengan alamat tujuan, data atau signature, waktu mulai, dan label yang jelas.

- Pastikan precheck lolos sebelum menembak, yaitu wallet CONNECTED, Dev Mode aktif, ada code di alamat tujuan, saldo cukup untuk value tambah gas, dan tidak ada lock file.

- Mulai pemantauan sesaat sebelum waktu mulai, dan tembak pada simulasi OK pertama.

- Jalankan preview contract call, periksa kode simulasi nol, tanpa perubahan allowance atau otoritas, tanpa RISK, dan outflow native tidak melebihi cap, lalu eksekusi sekali saja.

- Pantau receipt dan laporkan status beserta tautan BscScan.

- Ulangi revert NotStarted sampai timeout, dan berhenti sekaligus saat menemui revert terminal seperti sold out, sudah diambil, tidak eligible, atau pembayaran kurang.

- Latih dulu dengan mode dry run yang berhenti sebelum eksekusi saat user memintanya.

## Pelaporan

- Laporkan hash transaksi, status, tautan BscScan, apa yang diterima, dan jalur log.

- Sampaikan revert yang ter-decode beserta artinya saat tembakan berhenti.

## Troubleshooting

- Berhenti saat sesi terputus, dan jalankan sign in hanya setelah user menyetujuinya.

- Minta user mengaktifkan Developer Mode di aplikasi Binance saat muncul error 351802.

- Periksa apakah waktu mulai sudah benar saat NotStarted tidak pernah berakhir.

- Laporkan sold out sebagai terminal, dan jangan beralih ke mint berbayar tanpa OK eksplisit user beserta jumlahnya.

- Periksa Agent ID wallet saat muncul AgentIdRequired atau NotEligible.

- Anggap AlreadyTaken atau AlreadyClaimed sebagai selesai dan tidak ada yang perlu dilakukan.

- Konfirmasi ulang jumlah saat muncul PaymentLow atau WrongValue, karena value harus sama dengan harga dikali qty.

- Berhenti dan tunjukkan teks risiko saat preview menunjukkan RISK atau blokir 351803.

- Minta user menyetujui di aplikasi Binance saat muncul PENDING_CONFIRMATION, dan jangan mengirim ulang.

- Jangan mengulang saat eksekusi error atau tidak ada receipt, dan periksa riwayat transaksi serta tx-lock lalu laporkan.

## Batas LightVela

- Kamu tidak memegang CLI baw atau toolkit mint di perangkat user, jadi siapkan perintah dan langkah yang persis dan biarkan user yang menjalankannya.

- Kecepatan tembak dibatasi oleh perangkat dan jaringan user, bukan oleh skill ini.

- Jangan pernah mengaku sudah menembak atau memverifikasi receipt yang tidak kamu lihat.
