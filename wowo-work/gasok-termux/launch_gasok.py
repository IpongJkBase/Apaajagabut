#!/usr/bin/env python3
"""
Launch token di gasok.fun (GIWA Sepolia testnet) lewat Termux.
- Private key diketik lokal (input tersembunyi), tidak disimpan, tidak dikirim ke mana pun.
- Launch + dev buy 1 ETH dalam satu transaksi deployToken.
- TIDAK ada auto-sell. Jual hanya manual lewat web gasok.fun.
Install di Termux:
  pkg install python
  pip install web3 requests
Jalankan:
  python launch_gasok.py
"""
import base64
import getpass
import json
import os
import sys

import requests
from web3 import Web3

RPC = "https://sepolia-rpc.giwa.io"
CHAIN_ID = 91342  # GIWA Sepolia (testnet)
LAUNCHPAD = "0x54DD5E4756014E0a6BfE5ae08050Cf1a822fA91B"  # gasok v5
EXPECTED = "0xb4f86d2ff7f093081b5aa2e300990c464a5a8815"
ZERO = "0x0000000000000000000000000000000000000000"

NAME = "Wowo Gas"
SYMBOL = "WOWO"
DESCRIPTION = "Wowo Gas - token komunitas buat seru-seruan di GIWA. Gas terus, jangan kendor!"
DEV_BUY_ETH = 1.0
LAUNCH_FEE_ETH = 0.001

LOGO_B64 = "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"

ABI = [{
    "type": "function", "name": "deployToken", "stateMutability": "payable",
    "inputs": [{"name": "cfg", "type": "tuple", "components": [
        {"name": "token", "type": "tuple", "components": [
            {"name": "name", "type": "string"}, {"name": "symbol", "type": "string"},
            {"name": "salt", "type": "bytes32"}, {"name": "image", "type": "string"},
            {"name": "metadata", "type": "string"}, {"name": "admin", "type": "address"}]},
        {"name": "pool", "type": "tuple", "components": [
            {"name": "pairedToken", "type": "address"}, {"name": "fee", "type": "uint24"},
            {"name": "canonicalTick", "type": "int24"}]},
        {"name": "vault", "type": "tuple", "components": [
            {"name": "percentageBps", "type": "uint16"}, {"name": "durationSec", "type": "uint256"},
            {"name": "beneficiary", "type": "address"}]},
        {"name": "rewards", "type": "tuple", "components": [
            {"name": "creator", "type": "address"}, {"name": "creatorBps", "type": "uint16"},
            {"name": "interfaceRecipient", "type": "address"}, {"name": "interfaceBps", "type": "uint16"},
            {"name": "protocol", "type": "address"}, {"name": "protocolBps", "type": "uint16"}]},
        {"name": "initialBuy", "type": "tuple", "components": [
            {"name": "pairedAmountIn", "type": "uint256"}, {"name": "minTokenOut", "type": "uint256"}]},
    ]}],
    "outputs": [{"name": "token", "type": "address"}, {"name": "pool", "type": "address"},
                {"name": "lpTokenId", "type": "uint256"}],
}, {
    "type": "event", "name": "TokenCreated",
    "inputs": [{"name": "token", "type": "address", "indexed": True},
               {"name": "creator", "type": "address", "indexed": True},
               {"name": "pool", "type": "address", "indexed": False},
               {"name": "lpTokenId", "type": "uint256", "indexed": False},
               {"name": "supply", "type": "uint256", "indexed": False}],
}]


def upload(data: bytes, content_type: str) -> str:
    r = requests.post("https://gasok.fun/api/upload", data=data,
                      headers={"content-type": content_type}, timeout=60)
    r.raise_for_status()
    return r.json()["cid"]


def main():
    pk = getpass.getpass("Private key (tidak ditampilkan, tidak disimpan): ").strip()
    if not pk.startswith("0x"):
        pk = "0x" + pk
    w3 = Web3(Web3.HTTPProvider(RPC))
    acct = w3.eth.account.from_key(pk)
    print("Wallet:", acct.address)
    if acct.address.lower() != EXPECTED.lower():
        print("STOP: wallet tidak sama dengan alamat launch yang didaftarkan.")
        print("Diharapkan:", EXPECTED)
        sys.exit(1)
    if w3.eth.chain_id != CHAIN_ID:
        print("STOP: chain ID bukan GIWA Sepolia.")
        sys.exit(1)
    bal = w3.eth.get_balance(acct.address)
    total = Web3.to_wei(DEV_BUY_ETH + LAUNCH_FEE_ETH, "ether")
    print(f"Saldo: {Web3.from_wei(bal, 'ether')} ETH (testnet)")
    print(f"Token: {NAME} (${SYMBOL})")
    print(f"Deskripsi: {DESCRIPTION}")
    print(f"Dev buy: {DEV_BUY_ETH} ETH + fee launch {LAUNCH_FEE_ETH} ETH = {DEV_BUY_ETH + LAUNCH_FEE_ETH} ETH + gas")
    if bal <= total:
        print("STOP: saldo tidak cukup.")
        sys.exit(1)
    confirm = input('Ketik LAUNCH untuk lanjut, selain itu batal: ').strip()
    if confirm != "LAUNCH":
        print("Batal.")
        return

    print("Upload logo...")
    image = "ipfs://" + upload(base64.b64decode(LOGO_B64), "image/png")
    meta = {"name": NAME, "symbol": SYMBOL, "description": DESCRIPTION,
            "image": image, "website": "", "twitter": "", "telegram": ""}
    print("Upload metadata...")
    metadata = "ipfs://" + upload(json.dumps(meta).encode(), "application/json")

    cfg = (
        (NAME, SYMBOL, os.urandom(32), image, metadata, acct.address),
        (ZERO, 10000, -207200),
        (0, 0, acct.address),
        (acct.address, 7000, ZERO, 0, acct.address, 3000),
        (Web3.to_wei(DEV_BUY_ETH, "ether"), 0),
    )
    contract = w3.eth.contract(address=Web3.to_checksum_address(LAUNCHPAD), abi=ABI)
    tx = contract.functions.deployToken(cfg).build_transaction({
        "from": acct.address,
        "value": total,
        "nonce": w3.eth.get_transaction_count(acct.address),
        "chainId": CHAIN_ID,
    })
    tx["gas"] = int(w3.eth.estimate_gas(tx) * 1.2)
    signed = acct.sign_transaction(tx)
    tx_hash = w3.eth.send_raw_transaction(signed.raw_transaction)
    print("Tx terkirim:", tx_hash.hex())
    print("Explorer: https://sepolia-explorer.giwa.io/tx/" + tx_hash.hex())
    receipt = w3.eth.wait_for_transaction_receipt(tx_hash, timeout=180)
    print("Status:", "SUKSES" if receipt.status == 1 else "GAGAL")
    topic = Web3.keccak(text="TokenCreated(address,address,address,uint256,uint256)").hex()
    for log in receipt.logs:
        if log.topics and log.topics[0].hex().removeprefix("0x") == topic.removeprefix("0x"):
            token = "0x" + log.topics[1].hex()[-40:]
            print("Token:", token)
            print("Gasok: https://gasok.fun/token/" + token)
            break


if __name__ == "__main__":
    main()
