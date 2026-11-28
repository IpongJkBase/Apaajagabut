// Langkah 1: initiate withdrawal ETH dari Robinhood Chain Testnet -> Sepolia.
//   PRIVATE_KEY=0x... node withdraw.js 0.01
//   DRY_RUN=1 FROM_ADDRESS=0x... node withdraw.js 0.01   (tanpa kirim tx, cuma bangun request + estimasi gas)
// Hasil disimpan ke withdraw.json (dipakai status.js / claim.js).
// Dana TIDAK langsung sampai di Sepolia — lanjut ke status.js, lalu claim.js
// setelah challenge period testnet (~20 blok L1, hitungan menit — BUKAN 7 hari).
const fs = require('fs')
const { ethers } = require('ethers')
const { BigNumber } = require('@ethersproject/bignumber')
const { EthBridger } = require('@arbitrum/sdk')
const { ChildTransactionReceipt } = require('@arbitrum/sdk')
const { l1Provider, l2Provider, getNetwork, l2Wallet } = require('./config')

async function main() {
  const amountEth = process.argv[2]
  if (!amountEth || isNaN(Number(amountEth)) || Number(amountEth) <= 0) {
    console.error('Pakai: PRIVATE_KEY=0x... node withdraw.js <jumlahETH>   (contoh: node withdraw.js 0.01)')
    process.exit(1)
  }
  const dryRun = process.env.DRY_RUN === '1'
  const network = getNetwork()
  const ethBridger = new EthBridger(network)

  let from
  let signer = null
  if (dryRun) {
    from = process.env.FROM_ADDRESS || '0x0000000000000000000000000000000000000001'
    console.log('DRY RUN — tidak ada transaksi yang dikirim.')
  } else {
    signer = l2Wallet()
    from = await signer.getAddress()
  }

  const amount = BigNumber.from(ethers.parseEther(amountEth).toString())
  const destinationAddress = from // ETH kembali ke alamat yang sama di Sepolia
  console.log('From (L2)       :', from)
  console.log('Destination (L1):', destinationAddress)
  console.log('Amount          :', amountEth, 'ETH')

  const balance = await l2Provider.getBalance(from)
  console.log('Saldo L2        :', ethers.formatEther(balance), 'ETH')
  if (!dryRun && balance < amount.toBigInt()) {
    throw new Error('Saldo L2 kurang dari jumlah withdraw.')
  }

  // Bangun request withdraw (tanpa tanda tangan) + estimasi gas — jalan di dry-run juga.
  const req = await ethBridger.getWithdrawalRequest({ amount, from, destinationAddress })
  const txReq = req.txRequest
  console.log('Withdraw request OK — to:', txReq.to, '(ArbSys precompile) | value:', ethers.formatEther(BigInt(txReq.value.toString())), 'ETH | data:', String(txReq.data).slice(0, 42) + '...')
  try {
    const gas = await l2Provider.estimateGas({ ...txReq, value: BigInt(txReq.value.toString()), from })
    console.log('Estimasi gas L2 :', gas.toString())
  } catch (e) {
    console.log('Estimasi gas gagal (wajar di dry-run tanpa saldo):', e.message.slice(0, 200))
  }
  if (dryRun) {
    console.log('Dry-run selesai. Request valid — jalankan tanpa DRY_RUN + PRIVATE_KEY untuk mengirim.')
    return
  }

  console.log('Mengirim withdraw tx di Robinhood testnet...')
  const tx = await ethBridger.withdraw({ amount, from, destinationAddress, childSigner: signer })
  console.log('L2 tx hash:', tx.hash)
  const receipt = await tx.wait()
  console.log('L2 tx confirmed, block:', receipt.blockNumber)

  const l2Receipt = new ChildTransactionReceipt(receipt)
  const messages = await l2Receipt.getChildToParentMessages(l1Provider)
  console.log('Child-to-parent messages:', messages.length)
  const out = {
    l2TxHash: tx.hash,
    l2BlockNumber: receipt.blockNumber,
    amountEth,
    from,
    destinationAddress,
    createdAt: new Date().toISOString(),
  }
  fs.writeFileSync('withdraw.json', JSON.stringify(out, null, 2))
  console.log('Tersimpan ke withdraw.json. Lanjut: node status.js', tx.hash)
}

main().catch((e) => { console.error('GAGAL:', e.message); process.exit(1) })
