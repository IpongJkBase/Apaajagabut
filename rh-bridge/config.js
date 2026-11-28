// Shared config: Robinhood Chain Testnet (chain 46630) <-> Ethereum Sepolia (11155111)
// Contract addresses: docs.robinhood.com/chain/protocol-contracts (dibaca 2026-11-28,
// lalu diverifikasi on-chain: semua alamat punya code di Sepolia / testnet).
// confirmPeriodBlocks = 20 DIBACA LANGSUNG dari Rollup contract testnet
// (0xdc5F8E399DBd8a9F5F87AeC4C23Beb12431b386D) pada 2026-11-28 —
// BUKAN 7 hari seperti mainnet. Artinya klaim bisa dilakukan ~menit setelah
// assertion terkonfirmasi, bukan seminggu. Cek status nyata dengan status.js.
const { ethers } = require('ethers')
const { registerCustomArbitrumNetwork } = require('@arbitrum/sdk')

const L1_RPC = process.env.L1_RPC || 'https://ethereum-sepolia-rpc.publicnode.com'
const L2_RPC = process.env.L2_RPC || 'https://rpc.testnet.chain.robinhood.com'

const l1Provider = new ethers.JsonRpcProvider(L1_RPC)
const l2Provider = new ethers.JsonRpcProvider(L2_RPC)

const RH_TESTNET = {
  name: 'Robinhood Chain Testnet',
  chainId: 46630,
  parentChainId: 11155111,
  isTestnet: true,
  isCustom: true,
  confirmPeriodBlocks: 20, // dibaca dari Rollup contract, 2026-11-28
  ethBridge: {
    bridge: '0x96295BDad104eaD97cC08797b3dC68efF59CcF30',
    inbox: '0xF2939afA86F6f933A3CE17fCAB007907B6b0B7a4', // Delayed Inbox
    sequencerInbox: '0xA0D9dB3DC9791D54b5183C1C1866eFe1eCA7D414',
    outbox: '0x8D180Caf588f3Da027BEf1F42a106Da93F90b166',
    rollup: '0xdc5F8E399DBd8a9F5F87AeC4C23Beb12431b386D',
  },
  // tokenBridge sengaja tidak diisi: withdraw ETH hanya butuh ethBridge.
}

function getNetwork() {
  return registerCustomArbitrumNetwork(RH_TESTNET, { throwIfAlreadyRegistered: false })
}

function l2Wallet() {
  if (!process.env.PRIVATE_KEY) {
    throw new Error('PRIVATE_KEY belum di-set. Jalankan: PRIVATE_KEY=0x... node <script>. JANGAN kirim private key ke chat.')
  }
  return new ethers.Wallet(process.env.PRIVATE_KEY, l2Provider)
}

function l1Wallet() {
  if (!process.env.PRIVATE_KEY) {
    throw new Error('PRIVATE_KEY belum di-set. Jalankan: PRIVATE_KEY=0x... node <script>. JANGAN kirim private key ke chat.')
  }
  return new ethers.Wallet(process.env.PRIVATE_KEY, l1Provider)
}

module.exports = { l1Provider, l2Provider, getNetwork, l2Wallet, l1Wallet }
