// Cek status withdrawal: sudah bisa di-claim di Sepolia atau belum.
//   node status.js <l2TxHash>        (atau tanpa argumen: baca withdraw.json)
// Status: 0 = UNCONFIRMED (assertion belum terkonfirmasi), 1 = CONFIRMED (siap claim),
//         2 = EXECUTED (dana sudah sampai di Sepolia).
const fs = require('fs')
const { ethers } = require('ethers')
const { ChildTransactionReceipt } = require('@arbitrum/sdk')
const { l1Provider5, l2Provider5, getNetwork } = require('./config')

async function main() {
  getNetwork() // daftarkan chain 46630 ke SDK, kalau tidak: 'Unrecognized network 46630'
  let txHash = process.argv[2]
  if (!txHash && fs.existsSync('withdraw.json')) {
    txHash = JSON.parse(fs.readFileSync('withdraw.json', 'utf8')).l2TxHash
  }
  if (!txHash) {
    console.error('Pakai: node status.js <l2TxHash>   (atau jalankan dari folder yang berisi withdraw.json)')
    process.exit(1)
  }
  console.log('L2 tx:', txHash)
  const receipt = await l2Provider5.getTransactionReceipt(txHash)
  if (!receipt) {
    console.log('Receipt belum ada — tx belum terkonfirmasi di L2, atau hash salah.')
    return
  }
  const l2Receipt = new ChildTransactionReceipt(receipt)
  const messages = await l2Receipt.getChildToParentMessages(l1Provider5)
  if (!messages.length) {
    console.log('Tidak ada child-to-parent message di receipt ini — bukan tx withdraw?')
    return
  }
  const msg = messages[0]
  const status = await msg.status(l2Provider5)
  const names = ['UNCONFIRMED', 'CONFIRMED', 'EXECUTED']
  console.log('Status:', status, '-', names[status] || 'unknown')
  if (status === 0) {
    const block = await msg.getFirstExecutableBlock(l2Provider5)
    console.log('Perkiraan blok Sepolia pertama yang bisa execute:', block ? block.toString() : '(belum bisa dihitung)')
    const l1Block = await l1Provider5.getBlockNumber()
    console.log('Blok Sepolia saat ini:', l1Block)
  } else if (status === 1) {
    console.log('SIAP CLAIM. Jalankan: PRIVATE_KEY=0x... node claim.js', txHash)
  } else {
    console.log('Sudah di-claim. Cek saldo Sepolia di alamat tujuan.')
  }
}

main().catch((e) => { console.error('GAGAL:', e.message); process.exit(1) })
