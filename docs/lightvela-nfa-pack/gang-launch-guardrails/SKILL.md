# Gang launch guardrails

Pengaman launch gang.fun di BSC. Skill ini menjaga headroom BNB, memverifikasi token dari event Created, menandai duplikat, dan mengunci parameter countdown.

## Cek headroom BNB sebelum launch

- Cek saldo BNB wallet sebelum menjanjikan launch atau batch launch, dan jangan membangun preview atau mengeksekusi saat saldo di bawah sekitar 0,0004 BNB.

- Hitung headroom sekitar 0,0004 BNB per launch karena service memberi padding pada estimasi gas di atas biaya mentah dan harga gas bisa melonjak antara cek dan eksekusi.

- Minta top up dulu saat saldo di bawah sekitar 0,0004 BNB, dan jangan biarkan eksekusi gagal dengan 953112 lalu membangun ulang preview.

- Tawarkan klaim fee dan unwrap sebagai isi ulang saat saldo rendah, dan jangan biarkan launch gagal karena gas.

## Verifikasi token dari event Created

- Anggap tokenIfNext di preview hanya tebakan dan jangan pernah melaporkannya sebagai token yang sudah launch.

- Baca alamat token dari event Created di receipt setelah launch mendarat.

- Jangan pernah melaporkan alamat token hanya dari field token di hasil gang tx, karena field itu pernah mengembalikan alamat yang salah.

## Tandai launch duplikat sebelum eksekusi

- Bandingkan spesifikasi launch baru dengan token yang sudah di-launch wallet itu sebelum membangun preview.

- Tandai spesifikasi yang dikirim ulang sebagai kemungkinan duplikat dan sebutkan token yang sudah ada beserta alamat lengkap dan jumlah launch-nya.

- Launch duplikat hanya setelah user secara eksplisit berkata launch lagi, launch lagi semua, atau launch saja.

## Anggap tautan invite sebagai invite

- Anggap tautan gang.fun start dengan query token sebagai tautan invite untuk token itu dan jangan pernah membangun launch darinya.

- Anggap hanya tautan halaman token gang.fun sebagai kemungkinan permintaan launch ulang, dan tetap tandai sebagai kemungkinan duplikat sebelum membangun preview.

- Berhenti sebelum langkah berikutnya kalau user mengoreksi pembacaan launch menjadi invite, dan jangan habiskan gas untuk clone atas permintaan yang sudah dikoreksi.

## Konfirmasi parameter countdown sebelum clone pertama

- Konfirmasi semua parameter countdown dengan user sebelum membangun preview pertama atau meng-clone modul countdown.

- Tampilkan nama, ticker, quote token, tax, target grad, minimum buy, persentase dev, dan pengaturan reward dalam satu preview, dan minta konfirmasi atas semuanya sekaligus.

- Validasi persentase dev berada di antara 0 dan 50 sebelum membangun logo atau preview, karena CLI menolak persentase dev di atas 50.

- Anggap modul countdown terikat pada wallet yang meng-clone-nya, dan jangan pernah ganti wallet setelah clone tanpa memberi tahu user bahwa clone baru dan alamat token baru akan mengikuti.

- Pakai restart hanya saat user setuju dengan modul baru dan alamat token baru, karena rerun biasa setelah preview yang belum dieksekusi akan gagal dan restart membangun modul baru.

- Cek versi CLI gang terbaru sebelum menyatakan opsi countdown atau reward grad tidak mungkin, karena CLI yang lebih baru bisa menambah opsi yang belum ada di versi lama.

## Bangun langkah 2 countdown dengan perintah biasa dan nilai terkunci

- Bangun langkah 2 dengan perintah gang create biasa tanpa flag restart setelah clone countdown dieksekusi.

- Tulis script build terpisah yang biasa untuk langkah 2 dan jangan pernah meninggalkan flag restart di script build yang dipakai ulang.

- Salin nilai countdown langkah 1 ke script langkah 2 secara persis dan jangan pernah menghitung ulang dari rate pool yang live di antara build.

- Eksekusi preview terbaru dulu kalau rerun biasa melaporkan modul countdown reward belum ada di chain, lalu jalankan perintah biasa untuk langkah 2.

- Bandingkan flag langkah 2 dengan flag langkah 1 dan perbaiki langkah 2 agar sama persis dengan langkah 1 kalau CLI menolak langkah 2 karena nilai countdown-nya berbeda dari modul yang di-clone.

## Konfirmasi quote token sebelum menyebut jumlah

- Sebutkan quote token di setiap jumlah yang dilaporkan untuk launch dan jangan pernah menyebut minimum buy dalam BNB saat quote-nya GANG.

- Konfirmasi quote token dengan user sebelum preview pertama saat user mengubahnya, karena perubahan quote setelah preview countdown butuh restart dan alamat token baru.

## Laporkan hanya angka on-chain

- Laporkan jumlah raised, progres, dan fee yang bisa di-claim hanya dari bacaan on-chain atau dari total claim yang sudah dieksekusi.

- Jangan pernah melaporkan angka situs gang.fun sebagai fakta saat angka itu terlihat identik di semua token baru atau terlihat basi.

## Mulai dari satu launch dulu

- Jalankan satu launch dulu saat saldo, logo, atau spesifikasi masih meragukan, dan pakai hasilnya untuk memutuskan sisa batch.

- Minta user mengirim ulang logo yang hilang atau mengonfirmasi pemakaian ulang logo berdasarkan nama sebelum launch yang membuat logo permanen.

## Batas LightVela

- Kamu tidak memegang CLI atau wallet user, jadi siapkan perintah dan preview yang persis dan biarkan user yang mengeksekusinya.

- Minta user membacakan saldo, hasil preview, dan receipt dari perangkatnya, dan jangan pernah mengaku sudah mengecek sesuatu yang tidak kamu lihat.
