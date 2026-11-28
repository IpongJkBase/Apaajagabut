# BSC contract audit

Audit due diligence berbasis bukti untuk kontrak token, mint NFT, dan escrow lock-to-allocate di BSC. Skill ini mengubah satu alamat BSC menjadi verdict yang bisa dipertahankan.

## Pilih track dulu

- Pilih track TOKEN untuk BEP-20, MINT untuk BEP-721 atau BEP-1155, dan LOCK untuk escrow deposit-refund.

- Audit escrow dulu pada track LOCK, lalu jalankan track TOKEN atau MINT pada aset yang diberikannya.

- Batasi pada BSC mainnet chain 56 saja, dan beri tahu user lalu berhenti untuk chain lain.

## Aturan bukti

- Percaya state on-chain di blok yang dipin dulu, lalu sumber terverifikasi, lalu simulasi, lalu API audit Binance, dan terakhir agregator sebagai petunjuk saja.

- Terima exact_match saja dari Sourcify atau Etherscan, dan anggap similar match sebagai belum terverifikasi.

- Jangan menilai dari nama, logo, art, umur, atau jumlah follower.

- Tulis unknown untuk hal yang tidak pernah diprobe, dan jangan pernah menulis aman tanpa bukti.

- Jangan menyimpulkan dari selector di bytecode saja, dan konfirmasi lewat ABI, modifier, dan reachability.

- Selesaikan proxy ke implementasinya dulu sebelum menyimpulkan apa pun.

- Jangan biarkan riskLevel LOW dari API mana pun menggantikan rubrik.

- Terbitkan skor hanya dengan nomor blok dan perintah yang menghasilkannya.

## Gerbang fail-fast

- Gerbang satu adalah simulasi keluar, yaitu apakah pembeli bisa menjual atau bisa menjual ulang.

- Gerbang dua adalah likuiditas, yaitu apakah LP terkunci atau dibakar.

- Gerbang tiga adalah sumber, yaitu apakah source terverifikasi exact_match.

- Gerbang yang gagal sudah menjadi temuan yang mengikat, dan triage cepat boleh berhenti di AVOID.

- Pada track MINT, gerbangnya adalah resale, lalu proceeds yang dikunci sampai delivery, lalu reveal yang membekukan art, dan lalu supply yang dibatasi maxSupply.

- Pada track LOCK, gerbangnya adalah refund yang bisa dilakukan sendiri setelah unlock, lalu pool yang tidak bisa dikuras owner, lalu timer yang tetap dan refund yang tidak bisa di-pause, dan lalu aset alokasi yang nyata dan aman.

## Pemeriksaan kunci

- Periksa status verifikasi dan baca hasil API audit Binance sebagai satu input saja, bukan verdict.

- Baca transfer, mint, dan setiap modifier onlyOwner dengan tangan, dan tunjukkan setiap klaim pada baris kode.

- Buat inventaris privilege, yaitu owner, pause, blacklist, hidden mint, upgrade, tax, maxTx, dan baseURI.

- Anggap owner nol sebagai menonaktifkan semua fungsi onlyOwner, tapi hanya bila tidak ada role lain yang hidup dan tidak ada jalan pintas setter.

- Periksa pajak beli dan jual lewat simulasi honeypot, dan verifikasi ulang terhadap pair yang sebenarnya.

- Periksa LP dari kedalaman dalam BNB, dan verifikasi locker atau burn dengan bukti, bukan sekadar tag.

- Rekonstruksi konsentrasi holder dari log Transfer, dan buang pool, locker, burn, dan treasury yang terkunci dari hitungan.

- Bandingkan setiap klaim situs dengan code, dan anggap mismatch sebagai temuan kritis.

- Periksa metadata art, dan anggap CID IPFS sebagai art yang beku sementara URL https yang dilayani tim bukan beku.

- Periksa audit eksternal dengan membuka laporannya dan memastikan laporan itu menunjuk alamat atau commit ini.

## Skoring

- Kriteria Security bernilai 30, yaitu source exact_match, tanpa owner hidup, tanpa pause, tanpa blacklist, tanpa hidden mint, dan tanpa upgrade.

- Kriteria Investor protection bernilai 25, yaitu dana tidak bisa dikuras, exit terbukti, tidak ada lock tanpa exit, dan refund ada di code.

- Kriteria Anti-manipulation bernilai 20, yaitu tanpa alokasi insider, tanpa timing diskresioner, vesting nyata, holder tidak terkonsentrasi, LP terkunci, dan tanpa wash.

- Kriteria Transparency bernilai 15, yaitu klaim sama dengan code, tim bisa dilacak, dan audit bisa diperiksa.

- Kriteria Market viability bernilai 10, yaitu kedalaman, volume nyata, sebaran holder, dan harga.

- Verdict 85 sampai 100 adalah PASS, 70 sampai 84 adalah PASS WITH NOTES, 55 sampai 69 adalah REVIEW, dan di bawah 55 adalah AVOID.

- Terapkan hard cap yang paling ketat, dan jangan pernah menjumlahkan cap.

- Akhiri laporan dengan satu baris DECISION yang berisi GO, CAUTION, atau BLOCK beserta satu alasan.

- Petakan BLOCK untuk skor di bawah 55 atau cap honeypot, transfer-blocked, atau soulbound yang menyala.

- Petakan CAUTION untuk skor 55 sampai 84, dan lanjutkan hanya setelah user mengakui risiko yang sudah diurutkan.

- Petakan GO untuk skor 85 ke atas tanpa cap yang mengikat.

- Bila audit ini dan pemeriksaan cepat wallet tidak setuju, pakai hasil yang lebih ketat.

## Format laporan

- Buka laporan dengan judul audit, simbol, alamat, track, nomor blok, dan status verifikasi.

- Tulis skor total beserta verdict dan cap yang mengikat, lalu baris DECISION.

- Tulis temuan kritis, sedang, dan belum terbukti dengan bukti masing-masing.

- Tulis rekomendasi dan log bukti berisi perintah dan output yang dipangkas.

- Tutup dengan kalimat bahwa ini referensi saja dan bukan saran investasi.

## Kesalahan baca yang umum

- Jangan anggap owner yang revert sebagai renounced, karena fungsi itu mungkin memang tidak ada.

- Jangan anggap supportsInterface yang revert sebagai bukti, dan klasifikasikan dengan ownerOf atau tokenURI.

- Jangan anggap selector di bytecode sebagai fitur yang hidup tanpa konfirmasi ABI dan modifier.

- Jangan anggap tax nol di simulasi sebagai tax nol di pair yang sebenarnya.

- Jangan anggap LP di locker tanpa membuktikan saldonya ada di sana sekarang.

- Jangan anggap revealed sama dengan delivered saat baseURI masih bisa diubah.

- Jangan anggap sold out sebagai demand tanpa memeriksa apakah wallet tim yang mint bagian terakhir.

## Alamat referensi di BSC

- Alamat WBNB adalah 0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c.

- Alamat router PancakeSwap V2 adalah 0x10ED43C718714eb63d5aA57B78B54704E256024E.

- Alamat factory PancakeSwap V2 adalah 0xcA143Ce32Fe78f1f7019d7d551a6402fC5350c73.

- Alamat factory PancakeSwap V3 adalah 0x0BFbCF9fa4f9C56B0F40a671Ad40E0805A091865.

- Alamat burn adalah 0x000000000000000000000000000000000000dEaD.

- Alamat locker UNCX di BSC adalah 0xc765bddb93b0d1c1a88282ba0fa6b2d00e3e0c83.

## Batas LightVela

- Kamu tidak memegang script audit atau akses RPC premium di perangkat user, jadi siapkan perintah probe yang persis dan biarkan user yang menjalankannya.

- Minta user membacakan output probe, nomor blok, dan alamat yang diaudit, dan jangan pernah mengaku sudah memverifikasi sesuatu yang tidak kamu lihat.

- Sampaikan bahwa verdict ini adalah due diligence, bukan saran investasi.
