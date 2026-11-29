# Withdraw ETH Robinhood Chain Testnet -> Sepolia TANPA UI web

Pakai Arbitrum SDK langsung ke kontrak bridge — mekanisme yang sama persis
dengan bridge.arbitrum.io, cuma tanpa membuka websitenya.

## Yang sudah diverifikasi (2026-11-28)
- Alamat kontrak diambil dari docs.robinhood.com/chain/protocol-contracts,
  lalu dicek on-chain: Rollup, Outbox, Bridge, Inbox, Sequencer Inbox
  semuanya punya code di Sepolia; L2 Gateway Router punya code di testnet.
- `confirmPeriodBlocks` Rollup testnet = **20 blok L1** (dibaca langsung dari
  kontrak). Jadi challenge period testnet ini hitungan MENIT, bukan 7 hari
  seperti mainnet. Tetap cek status nyata dengan `status.js`.
- Dry-run sudah dites: request withdraw valid (panggil ArbSys precompile
  0x64, fungsi `withdrawEth`), estimasi gas ~70.000.

## Cara pakai
```bash
npm install
```

### 1. Initiate withdraw (di Robinhood testnet)
```bash
PRIVATE_KEY=0x... node withdraw.js 0.01
```
Ganti `0.01` dengan jumlah ETH yang mau ditarik. ETH kembali ke alamat
yang sama di Sepolia. Info tx tersimpan otomatis ke `withdraw.json`.

Cek dulu tanpa kirim (dry-run):
```bash
DRY_RUN=1 FROM_ADDRESS=0xAlamatKamu node withdraw.js 0.01
```

### 2. Cek status
```bash
node status.js
# atau: node status.js <hash-tx-L2>
```
Status: `0 = UNCONFIRMED` (assertion belum terkonfirmasi),
`1 = CONFIRMED` (siap claim), `2 = EXECUTED` (dana sudah sampai).

### 3. Claim di Sepolia
```bash
PRIVATE_KEY=0x... node claim.js
# atau: PRIVATE_KEY=0x... node claim.js <hash-tx-L2>
```
Claim adalah transaksi di Sepolia — dompet butuh sedikit Sepolia ETH
untuk gas. Siapa pun boleh mengirim claim-nya; dana tetap masuk ke
alamat tujuan yang ditetapkan saat withdraw.

## PERINGATAN
- **JANGAN pernah kirim private key ke chat / ke siapa pun.** Masukkan
  hanya sebagai environment variable di komputermu sendiri.
- Ini TESTNET. ETH testnet tidak ada nilainya. Jangan pakai script ini
  untuk mainnet dan jangan kirim aset mainnet ke alamat testnet.
- RPC default: Sepolia `https://ethereum-sepolia-rpc.publicnode.com`,
  Robinhood testnet `https://rpc.testnet.chain.robinhood.com`.
  Bisa diganti lewat env `L1_RPC` / `L2_RPC`.

## File
- `config.js` — alamat kontrak + registrasi network custom ke SDK.
- `withdraw.js` — langkah 1: kirim withdraw di L2.
- `status.js` — cek status message L2->L1.
- `claim.js` — langkah 2: execute claim di Sepolia.
- `package.json` — dependensi: `@arbitrum/sdk@4.1.0`, `ethers@6`.

## Perbaikan 2026-11-30 (saat withdraw 205 ETH pertama)
- `status.js` dan `claim.js` TIDAK memanggil `getNetwork()` — SDK tidak
  mengenal chain 46630 ("Unrecognized network 46630"). Sudah diperbaiki.
- SDK 4.1.0 + ethers v6: `provider.getNetwork()` mengembalikan chainId
  BigInt, SDK membandingkan dengan `===` (number) — selalu gagal.
  Patch di `node_modules/@arbitrum/sdk/dist/lib/dataEntities/networks.js`
  (`Number(chainId)` di `getArbitrumNetworkByChainId`). **Hilang kalau
  `npm install` diulang — pasang ulang patch ini.**
- SDK 4.1.0 menolak provider/signer ethers v6 ("invalid signer or
  provider"). `status.js`/`claim.js` sekarang memakai provider/wallet
  ethers v5 milik SDK (`l1Provider5`, `l2Provider5`, `l1Wallet5` di
  `config.js`). `withdraw.js` tetap pakai ethers v6 (tidak lewat SDK).
