// Claim MINIMAL: hanya butuh RPC Sepolia (tidak menyentuh RPC Robinhood testnet).
//   PRIVATE_KEY=0x... node claim-min.js
// Proof + parameter sudah dihitung di VM dan tersimpan di claim-params.json.
// Dana 205 ETH masuk ke alamat 'to' di claim-params.json (wallet kamu),
// bukan ke pengirim claim. Butuh sedikit Sepolia ETH untuk gas.
const fs = require('fs')
const { ethers } = require('ethers')

const SEP_RPC = process.env.L1_RPC || 'https://ethereum-sepolia-rpc.publicnode.com'
const OUTBOX_ABI = [
  'function executeTransaction(bytes32[] proof, uint256 index, address l2Sender, address to, uint256 l2Block, uint256 l1Block, uint256 l2Timestamp, uint256 value, bytes data)',
]

async function main() {
  if (!process.env.PRIVATE_KEY) {
    console.error('PRIVATE_KEY belum di-set. Jalankan: PRIVATE_KEY=0x... node claim-min.js')
    process.exit(1)
  }
  const p = JSON.parse(fs.readFileSync('claim-params.json', 'utf8'))
  const provider = new ethers.JsonRpcProvider(SEP_RPC)
  const signer = new ethers.Wallet(process.env.PRIVATE_KEY, provider)
  console.log('Claimer:', await signer.getAddress())
  console.log('Tujuan:', p.to, '| Jumlah:', (BigInt(p.value) / 10n ** 18n).toString(), 'ETH')
  const outbox = new ethers.Contract(p.outbox, OUTBOX_ABI, signer)
  console.log('Mengirim claim tx di Sepolia...')
  const tx = await outbox.executeTransaction(
    p.proof, p.index, p.l2Sender, p.to, p.l2Block, p.l1Block, p.l2Timestamp, p.value, p.data
  )
  console.log('Claim tx hash:', tx.hash)
  const r = await tx.wait()
  console.log('Claim confirmed, blok Sepolia:', r.blockNumber, '| status:', r.status === 1 ? 'SUKSES' : 'GAGAL')
  const bal = await provider.getBalance(p.to)
  console.log('Saldo Sepolia tujuan sekarang:', ethers.formatEther(bal), 'ETH')
}

main().catch((e) => { console.error('GAGAL:', e.message); process.exit(1) })
