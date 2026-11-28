// Langkah 2: claim ETH di Sepolia setelah status CONFIRMED.
//   PRIVATE_KEY=0x... node claim.js <l2TxHash>   (atau tanpa argumen: baca withdraw.json)
// Claim ini transaksi di SEPOLIA — butuh sedikit Sepolia ETH untuk gas.
// Siapa pun boleh mengirim claim-nya; dana tetap masuk ke destinationAddress
// yang ditetapkan saat withdraw (bukan ke pengirim claim).
const fs = require('fs')
const { ChildTransactionReceipt } = require('@arbitrum/sdk')
const { l1Provider, l2Provider, l1Wallet } = require('./config')

async function main() {
  let txHash = process.argv[2]
  if (!txHash && fs.existsSync('withdraw.json')) {
    txHash = JSON.parse(fs.readFileSync('withdraw.json', 'utf8')).l2TxHash
  }
  if (!txHash) {
    console.error('Pakai: PRIVATE_KEY=0x... node claim.js <l2TxHash>')
    process.exit(1)
  }
  const signer = l1Wallet()
  console.log('Claimer (L1):', await signer.getAddress())
  const receipt = await l2Provider.getTransactionReceipt(txHash)
  if (!receipt) throw new Error('Receipt L2 tidak ditemukan.')
  const l2Receipt = new ChildTransactionReceipt(receipt)
  const messages = await l2Receipt.getChildToParentMessages(signer)
  if (!messages.length) throw new Error('Tidak ada child-to-parent message di receipt ini.')
  const msg = messages[0]
  const status = await msg.status(l2Provider)
  console.log('Status saat ini:', status, '(0=UNCONFIRMED, 1=CONFIRMED, 2=EXECUTED)')
  if (status === 2) {
    console.log('Sudah di-claim sebelumnya. Tidak ada yang perlu dilakukan.')
    return
  }
  if (status === 0) {
    console.log('Belum CONFIRMED — assertion belum terkonfirmasi di Sepolia. Tunggu, lalu cek node status.js', txHash)
    return
  }
  console.log('Mengirim claim tx di Sepolia...')
  const tx = await msg.execute(l2Provider)
  console.log('Claim tx hash:', tx.hash)
  const r = await tx.wait()
  console.log('Claim confirmed, blok Sepolia:', r.blockNumber, '| status:', r.status === 1 ? 'SUKSES' : 'GAGAL')
  console.log('Cek saldo Sepolia di alamat tujuan.')
}

main().catch((e) => { console.error('GAGAL:', e.message); process.exit(1) })
